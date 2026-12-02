-- ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
--                            Copyright (C) 2021-2030 Sylvain LAURENT, IRAP Toulouse.
-- ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
--                            This file is part of the ATHENA X-IFU DRE Time Domain Multiplexing Firmware.
--
--                            dmx-fw is free software: you can redistribute it and/or modify
--                            it under the terms of the GNU General Public License as published by
--                            the Free Software Foundation, either version 3 of the License, or
--                            (at your option) any later version.
--
--                            This program is distributed in the hope that it will be useful,
--                            but WITHOUT ANY WARRANTY; without even the implied warranty of
--                            MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
--                            GNU General Public License for more details.
--
--                            You should have received a copy of the GNU General Public License
--                            along with this program.  If not, see <https://www.gnu.org/licenses/>.
-- ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
--    email                   slaurent@nanoxplore.com
--!   @file                   mem_scrubbing.vhd
-- ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
--    Automatic Generation    No
--    Code Rules Reference    SOC of design and VHDL handbook for VLSI development, CNES Edition (v2.1)
-- ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
--!   @details                Memory scrubbing with ping-pong buffer bit for address management.
--!                           Initialization memory sequency at start
-- ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
library ieee;
use     ieee.std_logic_1164.all;
use     ieee.numeric_std.all;

library work;
use     work.pkg_type.all;
use     work.pkg_project.all;

entity mem_scrubbing is generic (
         g_MEM_ADD_S          : integer                                                                     ; --! Memory address size (no ping-pong buffer bit)
         g_MEM_DATA_S         : integer                                                                     ; --! Memory Data to write in memory size
         g_MEM_INIT           : integer_vector                                                                --! Memory content at initialization
   ); port (
         i_rst                : in     std_logic                                                            ; --! Reset asynchronous assertion, synchronous de-assertion ('0' = Inactive, '1' = Active)
         i_clk                : in     std_logic                                                            ; --! System Clock

         i_mem_no_scrub       : in     t_mem( add(g_MEM_ADD_S-1 downto 0), data_w(g_MEM_DATA_S-1 downto 0)) ; --! Memory signals no scrubbing
         o_mem_with_scrub     : out    t_mem( add(g_MEM_ADD_S   downto 0), data_w(g_MEM_DATA_S-1 downto 0))   --! Memory signals with scrubbing and ping-pong buffer bit for address management
   );
end entity mem_scrubbing;

architecture RTL of mem_scrubbing is
signal   mem_add_pp           : std_logic                                                                   ; --! Memory : ping-pong buffer bit for address management
signal   mem_add_scrub        : std_logic_vector(g_MEM_ADD_S+1 downto 0)                                    ; --! Memory : address with ping-pong buffer bit scrubbed

begin

   -- ------------------------------------------------------------------------------------------------------
   --!   Memory signals management
   -- ------------------------------------------------------------------------------------------------------
   P_mem_sig : process (i_rst, i_clk)
   begin

      if i_rst = c_RST_LEV_ACT then
         mem_add_pp              <= c_MEM_STR_ADD_PP_DEF;
         mem_add_scrub           <= c_ZERO(mem_add_scrub'range);
         o_mem_with_scrub.add    <= c_ZERO(o_mem_with_scrub.add'range);
         o_mem_with_scrub.we     <= c_LOW_LEV;
         o_mem_with_scrub.data_w <= c_ZERO(o_mem_with_scrub.data_w'range);

      elsif rising_edge(i_clk) then
         if i_mem_no_scrub.pp = c_HGH_LEV then
            mem_add_pp <= not(mem_add_pp);

         end if;

         if mem_add_scrub(mem_add_scrub'high) = c_LOW_LEV then
            mem_add_scrub           <= std_logic_vector(unsigned(mem_add_scrub) + 1);
            o_mem_with_scrub.add    <= mem_add_scrub(o_mem_with_scrub.add'range);
            o_mem_with_scrub.we     <= c_HGH_LEV;
            o_mem_with_scrub.data_w <= std_logic_vector(to_unsigned(g_MEM_INIT(to_integer(unsigned(mem_add_scrub))), o_mem_with_scrub.data_w'length));

         elsif i_mem_no_scrub.cs = c_LOW_LEV then
            mem_add_scrub(mem_add_scrub'high-1 downto 0) <= std_logic_vector(unsigned(mem_add_scrub(mem_add_scrub'high-1 downto 0)) + 1);
            o_mem_with_scrub.add    <= mem_add_scrub(o_mem_with_scrub.add'range);
            o_mem_with_scrub.we     <= c_LOW_LEV;
            o_mem_with_scrub.data_w <= i_mem_no_scrub.data_w;

         else
            o_mem_with_scrub.add    <= (i_mem_no_scrub.we xor mem_add_pp) & i_mem_no_scrub.add;
            o_mem_with_scrub.we     <= i_mem_no_scrub.we;
            o_mem_with_scrub.data_w <= i_mem_no_scrub.data_w;

         end if;

      end if;

   end process P_mem_sig;

   o_mem_with_scrub.pp     <= mem_add_pp;
   o_mem_with_scrub.cs     <= c_HGH_LEV;

end architecture RTL;
