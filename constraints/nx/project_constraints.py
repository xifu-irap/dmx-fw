# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#                            Copyright (C) 2021-2030 Sylvain LAURENT, IRAP Toulouse.
# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#                            This file is part of the ATHENA X-IFU DRE Time Domain Multiplexing Firmware.
#
#                            dmx-fw is free software: you can redistribute it and/or modify
#                            it under the terms of the GNU General Public License as published by
#                            the Free Software Foundation, either version 3 of the License, or
#                            (at your option) any later version.
#
#                            This program is distributed in the hope that it will be useful,
#                            but WITHOUT ANY WARRANTY; without even the implied warranty of
#                            MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#                            GNU General Public License for more details.
#
#                            You should have received a copy of the GNU General Public License
#                            along with this program.  If not, see <https://www.gnu.org/licenses/>.
# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#    email                   slaurent@nanoxplore.com
#    @file                   project_constraints.py
# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#    @details                Nx project constraints
# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
from nxpython import *

class Region:
    def __init__(self, name, col, row, width, height):
        self.n  = name
        self.c  = col
        self.r  = row
        self.w  = width
        self.h  = height
        self.c2 = col + width   # Col2
        self.r2 = row + height  # Row2

def synthesis_constraints(p,modelboard):
    if   modelboard == 'dk':

        # ------------------------------------------------------------------------------------------------------
        #   Region creation
        # ------------------------------------------------------------------------------------------------------
        RESET           = Region('RESET'        , 25, 14,  1,  1)

        SQM_ADC_0       = Region('SQM_ADC_0'    , 12,  4,  1,  3)
        SQM_ADC_1       = Region('SQM_ADC_1'    , 35,  4,  1,  3)
        SQM_ADC_2       = Region('SQM_ADC_2'    , 12, 18,  1,  3)
        SQM_ADC_3       = Region('SQM_ADC_3'    , 35, 18,  1,  3)

        ERR_AVERAGE_0   = Region('ERR_AVERAGE_0', 13,  4,  1,  3)
        ERR_AVERAGE_1   = Region('ERR_AVERAGE_1', 36,  4,  1,  3)
        ERR_AVERAGE_2   = Region('ERR_AVERAGE_2', 13, 18,  1,  3)
        ERR_AVERAGE_3   = Region('ERR_AVERAGE_3', 36, 18,  1,  3)

        SQA_UND_SMP_0   = Region('SQA_UND_SMP_0', 13,  8,  7,  3)
        SQA_UND_SMP_1   = Region('SQA_UND_SMP_1', 36,  8,  7,  3)
        SQA_UND_SMP_2   = Region('SQA_UND_SMP_2', 13, 14,  7,  3)
        SQA_UND_SMP_3   = Region('SQA_UND_SMP_3', 36, 14,  7,  3)

        ERR_PROC_0      = Region('ERR_PROC_0',     7,  8,  6,  3)
        ERR_PROC_1      = Region('ERR_PROC_1',    30,  8,  6,  3)
        ERR_PROC_2      = Region('ERR_PROC_2',     7, 14,  6,  3)
        ERR_PROC_3      = Region('ERR_PROC_3',    30, 14,  6,  3)

        RELOCK_0        = Region('RELOCK_0',       5,  8,  2,  3)
        RELOCK_1        = Region('RELOCK_1',      28,  8,  2,  3)
        RELOCK_2        = Region('RELOCK_2',       5, 14,  2,  3)
        RELOCK_3        = Region('RELOCK_3',      28, 14,  2,  3)

        SQM_FBK_0       = Region('SQM_FBK_0'    ,  9,  4,  2,  3)
        SQM_FBK_1       = Region('SQM_FBK_1'    , 32,  4,  2,  3)
        SQM_FBK_2       = Region('SQM_FBK_2'    ,  9, 18,  2,  3)
        SQM_FBK_3       = Region('SQM_FBK_3'    , 32, 18,  2,  3)

        SQM_DAC_0       = Region('SQM_DAC_0'    , 11,  4,  1,  3)
        SQM_DAC_1       = Region('SQM_DAC_1'    , 34,  4,  1,  3)
        SQM_DAC_2       = Region('SQM_DAC_2'    , 11, 18,  1,  3)
        SQM_DAC_3       = Region('SQM_DAC_3'    , 34, 18,  1,  3)

        EP_CMD          = Region('EP_CMD'       , 37,  6,  1,  1)
        REGISTER_MGT    = Region('REGISTER_MGT' , 20,  8,  8, 10)
        HK_MGT          = Region('HK_MGT'       , 19, 12,  1,  1)

        SCIENCE_MGT     = Region('SCIENCE_MGT'  , 27,  2,  2,  2)

        # ------------------------------------------------------------------------------------------------------
        #   Reset
        # ------------------------------------------------------------------------------------------------------
        p.addModule('rst_gen(XFC92C2C2)', 'I_top_dmx_dm_clk|I_rst_clk_mgt.I_rst', 'rst', 'Soft')
        p.addModule('rst_gen(X0FAADB23)', 'I_top_dmx_dm_clk|I_rst_clk_mgt.I_rst_adc_dac', 'rst_sqm_adc_dac', 'Soft')

        p.addRegion(RESET.n, RESET.c, RESET.r, RESET.w, RESET.h, False)
        p.confineModule('rst', RESET.n)
        p.confineModule('rst_sqm_adc_dac', RESET.n)

        # ------------------------------------------------------------------------------------------------------
        #   SQUID MUX ADC management constraints
        # ------------------------------------------------------------------------------------------------------
        p.addModule('squid_adc_mgt', 'I_top_dmx_dm_clk|G_column_mgt[0].I_squid_adc_mgt', 'squid_adc_mgt_0', 'Soft')
        p.addModule('squid_adc_mgt', 'I_top_dmx_dm_clk|G_column_mgt[1].I_squid_adc_mgt', 'squid_adc_mgt_1', 'Soft')
        p.addModule('squid_adc_mgt', 'I_top_dmx_dm_clk|G_column_mgt[2].I_squid_adc_mgt', 'squid_adc_mgt_2', 'Soft')
        p.addModule('squid_adc_mgt', 'I_top_dmx_dm_clk|G_column_mgt[3].I_squid_adc_mgt', 'squid_adc_mgt_3', 'Soft')

        p.addRegion(SQM_ADC_0.n, SQM_ADC_0.c, SQM_ADC_0.r, SQM_ADC_0.w, SQM_ADC_0.h, False)
        p.addRegion(SQM_ADC_1.n, SQM_ADC_1.c, SQM_ADC_1.r, SQM_ADC_1.w, SQM_ADC_1.h, False)
        p.addRegion(SQM_ADC_2.n, SQM_ADC_2.c, SQM_ADC_2.r, SQM_ADC_2.w, SQM_ADC_2.h, False)
        p.addRegion(SQM_ADC_3.n, SQM_ADC_3.c, SQM_ADC_3.r, SQM_ADC_3.w, SQM_ADC_3.h, False)

        p.confineModule('squid_adc_mgt_0', SQM_ADC_0.n)
        p.confineModule('squid_adc_mgt_1', SQM_ADC_1.n)
        p.confineModule('squid_adc_mgt_2', SQM_ADC_2.n)
        p.confineModule('squid_adc_mgt_3', SQM_ADC_3.n)

        # ------------------------------------------------------------------------------------------------------
        #   SQUID MUX DAC management constraints
        # ------------------------------------------------------------------------------------------------------
        p.addModule('sqm_dac_mgt(X0097C298)', 'I_top_dmx_dm_clk|G_column_mgt[0].I_sqm_dac_mgt', 'sqm_dac_mgt_0', 'Soft')
        p.addModule('sqm_dac_mgt(XECC18118)', 'I_top_dmx_dm_clk|G_column_mgt[1].I_sqm_dac_mgt', 'sqm_dac_mgt_1', 'Soft')
        p.addModule('sqm_dac_mgt(XECC18118)', 'I_top_dmx_dm_clk|G_column_mgt[2].I_sqm_dac_mgt', 'sqm_dac_mgt_2', 'Soft')
        p.addModule('sqm_dac_mgt(X0097C298)', 'I_top_dmx_dm_clk|G_column_mgt[3].I_sqm_dac_mgt', 'sqm_dac_mgt_3', 'Soft')

        p.addRegion(SQM_DAC_0.n, SQM_DAC_0.c, SQM_DAC_0.r, SQM_DAC_0.w, SQM_DAC_0.h, False)
        p.addRegion(SQM_DAC_1.n, SQM_DAC_1.c, SQM_DAC_1.r, SQM_DAC_1.w, SQM_DAC_1.h, False)
        p.addRegion(SQM_DAC_2.n, SQM_DAC_2.c, SQM_DAC_2.r, SQM_DAC_2.w, SQM_DAC_2.h, False)
        p.addRegion(SQM_DAC_3.n, SQM_DAC_3.c, SQM_DAC_3.r, SQM_DAC_3.w, SQM_DAC_3.h, False)

        p.confineModule('sqm_dac_mgt_0', SQM_DAC_0.n)
        p.confineModule('sqm_dac_mgt_1', SQM_DAC_1.n)
        p.confineModule('sqm_dac_mgt_2', SQM_DAC_2.n)
        p.confineModule('sqm_dac_mgt_3', SQM_DAC_3.n)

        # ------------------------------------------------------------------------------------------------------
        #   EP SPI constraints
        # ------------------------------------------------------------------------------------------------------
        p.addModule('spi_slave(XCA4B7C09)', 'I_top_dmx_dm_clk|I_ep_cmd|I_spi_slave', 'ep_cmd_spi_slave', 'Soft')
        p.addRegion(EP_CMD.n, EP_CMD.c, EP_CMD.r, EP_CMD.w, EP_CMD.h, False)
        p.confineModule('ep_cmd_spi_slave', EP_CMD.n)

        p.addModule('ep_cmd', 'I_top_dmx_dm_clk|I_ep_cmd', 'ep_cmd', 'Soft')
        p.addRegion(REGISTER_MGT.n, REGISTER_MGT.c, REGISTER_MGT.r, REGISTER_MGT.w, REGISTER_MGT.h, False)
        p.confineModule('ep_cmd', REGISTER_MGT.n)

        # ------------------------------------------------------------------------------------------------------
        #   Science constraints
        # ------------------------------------------------------------------------------------------------------
        p.addModule('science_data_mgt',     'I_top_dmx_dm_clk|I_science_data_mgt', 'science_data_mgt', 'Soft')
        p.addModule('science_data_sync_ck', 'I_top_dmx_dm_clk|I_sc_data_sync_ck',  'science_data_sync_ck', 'Soft')

        p.addRegion(SCIENCE_MGT.n, SCIENCE_MGT.c, SCIENCE_MGT.r, SCIENCE_MGT.w, SCIENCE_MGT.h, False)
        p.confineModule('science_data_mgt',     SCIENCE_MGT.n)
        p.confineModule('science_data_sync_ck', SCIENCE_MGT.n)

        # ------------------------------------------------------------------------------------------------------
        #   Process constraints
        # ------------------------------------------------------------------------------------------------------
        p.addModule('err_average', 'I_top_dmx_dm_clk|G_column_mgt[0].I_squid_data_proc.I_err_average', 'err_average_0', 'Soft')
        p.addModule('err_average', 'I_top_dmx_dm_clk|G_column_mgt[1].I_squid_data_proc.I_err_average', 'err_average_1', 'Soft')
        p.addModule('err_average', 'I_top_dmx_dm_clk|G_column_mgt[2].I_squid_data_proc.I_err_average', 'err_average_2', 'Soft')
        p.addModule('err_average', 'I_top_dmx_dm_clk|G_column_mgt[3].I_squid_data_proc.I_err_average', 'err_average_3', 'Soft')

        p.addRegion(ERR_AVERAGE_0.n, ERR_AVERAGE_0.c, ERR_AVERAGE_0.r, ERR_AVERAGE_0.w, ERR_AVERAGE_0.h, False)
        p.addRegion(ERR_AVERAGE_1.n, ERR_AVERAGE_1.c, ERR_AVERAGE_1.r, ERR_AVERAGE_1.w, ERR_AVERAGE_1.h, False)
        p.addRegion(ERR_AVERAGE_2.n, ERR_AVERAGE_2.c, ERR_AVERAGE_2.r, ERR_AVERAGE_2.w, ERR_AVERAGE_2.h, False)
        p.addRegion(ERR_AVERAGE_3.n, ERR_AVERAGE_3.c, ERR_AVERAGE_3.r, ERR_AVERAGE_3.w, ERR_AVERAGE_3.h, False)

        p.confineModule('err_average_0', ERR_AVERAGE_0.n)
        p.confineModule('err_average_1', ERR_AVERAGE_1.n)
        p.confineModule('err_average_2', ERR_AVERAGE_2.n)
        p.confineModule('err_average_3', ERR_AVERAGE_3.n)

        p.addModule('sqa_under_samp', 'I_top_dmx_dm_clk|G_column_mgt[0].I_squid_data_proc.I_sqa_under_samp', 'sqa_under_samp_0', 'Soft')
        p.addModule('sqa_under_samp', 'I_top_dmx_dm_clk|G_column_mgt[1].I_squid_data_proc.I_sqa_under_samp', 'sqa_under_samp_1', 'Soft')
        p.addModule('sqa_under_samp', 'I_top_dmx_dm_clk|G_column_mgt[2].I_squid_data_proc.I_sqa_under_samp', 'sqa_under_samp_2', 'Soft')
        p.addModule('sqa_under_samp', 'I_top_dmx_dm_clk|G_column_mgt[3].I_squid_data_proc.I_sqa_under_samp', 'sqa_under_samp_3', 'Soft')

        p.addRegion(SQA_UND_SMP_0.n, SQA_UND_SMP_0.c, SQA_UND_SMP_0.r, SQA_UND_SMP_0.w, SQA_UND_SMP_0.h, False)
        p.addRegion(SQA_UND_SMP_1.n, SQA_UND_SMP_1.c, SQA_UND_SMP_1.r, SQA_UND_SMP_1.w, SQA_UND_SMP_1.h, False)
        p.addRegion(SQA_UND_SMP_2.n, SQA_UND_SMP_2.c, SQA_UND_SMP_2.r, SQA_UND_SMP_2.w, SQA_UND_SMP_2.h, False)
        p.addRegion(SQA_UND_SMP_3.n, SQA_UND_SMP_3.c, SQA_UND_SMP_3.r, SQA_UND_SMP_3.w, SQA_UND_SMP_3.h, False)

        p.confineModule('sqa_under_samp_0', SQA_UND_SMP_0.n)
        p.confineModule('sqa_under_samp_1', SQA_UND_SMP_1.n)
        p.confineModule('sqa_under_samp_2', SQA_UND_SMP_2.n)
        p.confineModule('sqa_under_samp_3', SQA_UND_SMP_3.n)

        p.addModule('relock', 'I_top_dmx_dm_clk|G_column_mgt[0].I_squid_data_proc.I_relock', 'relock_0', 'Soft')
        p.addModule('relock', 'I_top_dmx_dm_clk|G_column_mgt[1].I_squid_data_proc.I_relock', 'relock_1', 'Soft')
        p.addModule('relock', 'I_top_dmx_dm_clk|G_column_mgt[2].I_squid_data_proc.I_relock', 'relock_2', 'Soft')
        p.addModule('relock', 'I_top_dmx_dm_clk|G_column_mgt[3].I_squid_data_proc.I_relock', 'relock_3', 'Soft')

        p.addRegion(RELOCK_0.n, RELOCK_0.c, RELOCK_0.r, RELOCK_0.w, RELOCK_0.h, False)
        p.addRegion(RELOCK_1.n, RELOCK_1.c, RELOCK_1.r, RELOCK_1.w, RELOCK_1.h, False)
        p.addRegion(RELOCK_2.n, RELOCK_2.c, RELOCK_2.r, RELOCK_2.w, RELOCK_2.h, False)
        p.addRegion(RELOCK_3.n, RELOCK_3.c, RELOCK_3.r, RELOCK_3.w, RELOCK_3.h, False)

        p.confineModule('relock_0', RELOCK_0.n)
        p.confineModule('relock_1', RELOCK_1.n)
        p.confineModule('relock_2', RELOCK_2.n)
        p.confineModule('relock_3', RELOCK_3.n)

        p.addModule('sqm_fbk_mgt', 'I_top_dmx_dm_clk|G_column_mgt[0].I_sqm_fbk_mgt', 'sqm_fbk_mgt_0', 'Soft')
        p.addModule('sqm_fbk_mgt', 'I_top_dmx_dm_clk|G_column_mgt[1].I_sqm_fbk_mgt', 'sqm_fbk_mgt_1', 'Soft')
        p.addModule('sqm_fbk_mgt', 'I_top_dmx_dm_clk|G_column_mgt[2].I_sqm_fbk_mgt', 'sqm_fbk_mgt_2', 'Soft')
        p.addModule('sqm_fbk_mgt', 'I_top_dmx_dm_clk|G_column_mgt[3].I_sqm_fbk_mgt', 'sqm_fbk_mgt_3', 'Soft')

        p.addRegion(SQM_FBK_0.n, SQM_FBK_0.c, SQM_FBK_0.r, SQM_FBK_0.w, SQM_FBK_0.h, False)
        p.addRegion(SQM_FBK_1.n, SQM_FBK_1.c, SQM_FBK_1.r, SQM_FBK_1.w, SQM_FBK_1.h, False)
        p.addRegion(SQM_FBK_2.n, SQM_FBK_2.c, SQM_FBK_2.r, SQM_FBK_2.w, SQM_FBK_2.h, False)
        p.addRegion(SQM_FBK_3.n, SQM_FBK_3.c, SQM_FBK_3.r, SQM_FBK_3.w, SQM_FBK_3.h, False)

        p.confineModule('sqm_fbk_mgt_0', SQM_FBK_0.n)
        p.confineModule('sqm_fbk_mgt_1', SQM_FBK_1.n)
        p.confineModule('sqm_fbk_mgt_2', SQM_FBK_2.n)
        p.confineModule('sqm_fbk_mgt_3', SQM_FBK_3.n)

        p.addModule('squid_data_proc_mem', 'I_top_dmx_dm_clk|G_column_mgt[0].I_squid_data_proc.I_squid_data_prc_mem', 'squid_data_proc_mem_0', 'Soft')
        p.addModule('squid_data_proc_mem', 'I_top_dmx_dm_clk|G_column_mgt[1].I_squid_data_proc.I_squid_data_prc_mem', 'squid_data_proc_mem_1', 'Soft')
        p.addModule('squid_data_proc_mem', 'I_top_dmx_dm_clk|G_column_mgt[2].I_squid_data_proc.I_squid_data_prc_mem', 'squid_data_proc_mem_2', 'Soft')
        p.addModule('squid_data_proc_mem', 'I_top_dmx_dm_clk|G_column_mgt[3].I_squid_data_proc.I_squid_data_prc_mem', 'squid_data_proc_mem_3', 'Soft')

        p.addModule('err_proc', 'I_top_dmx_dm_clk|G_column_mgt[0].I_squid_data_proc.I_err_proc', 'err_proc_0', 'Soft')
        p.addModule('err_proc', 'I_top_dmx_dm_clk|G_column_mgt[1].I_squid_data_proc.I_err_proc', 'err_proc_1', 'Soft')
        p.addModule('err_proc', 'I_top_dmx_dm_clk|G_column_mgt[2].I_squid_data_proc.I_err_proc', 'err_proc_2', 'Soft')
        p.addModule('err_proc', 'I_top_dmx_dm_clk|G_column_mgt[3].I_squid_data_proc.I_err_proc', 'err_proc_3', 'Soft')

        p.addRegion(ERR_PROC_0.n, ERR_PROC_0.c, ERR_PROC_0.r, ERR_PROC_0.w, ERR_PROC_0.h, False)
        p.addRegion(ERR_PROC_1.n, ERR_PROC_1.c, ERR_PROC_1.r, ERR_PROC_1.w, ERR_PROC_1.h, False)
        p.addRegion(ERR_PROC_2.n, ERR_PROC_2.c, ERR_PROC_2.r, ERR_PROC_2.w, ERR_PROC_2.h, False)
        p.addRegion(ERR_PROC_3.n, ERR_PROC_3.c, ERR_PROC_3.r, ERR_PROC_3.w, ERR_PROC_3.h, False)

        p.confineModule('squid_data_proc_mem_0', ERR_PROC_0.n)
        p.confineModule('squid_data_proc_mem_1', ERR_PROC_1.n)
        p.confineModule('squid_data_proc_mem_2', ERR_PROC_2.n)
        p.confineModule('squid_data_proc_mem_3', ERR_PROC_3.n)

        p.confineModule('err_proc_0', ERR_PROC_0.n)
        p.confineModule('err_proc_1', ERR_PROC_1.n)
        p.confineModule('err_proc_2', ERR_PROC_2.n)
        p.confineModule('err_proc_3', ERR_PROC_3.n)

        # ------------------------------------------------------------------------------------------------------
        #   Internal constraints
        # ------------------------------------------------------------------------------------------------------
        p.addModule('register_mgt', 'I_top_dmx_dm_clk|I_register_mgt', 'register_mgt', 'Soft')
        p.confineModule('register_mgt', REGISTER_MGT.n)

        p.addModule('spi_slave(XE62E9FBB)', 'I_hk_spi_slave', 'hk_spi_slave', 'Soft')
        p.addRegion(HK_MGT.n, HK_MGT.c, HK_MGT.r, HK_MGT.w, HK_MGT.h, False)
        p.confineModule('hk_spi_slave', HK_MGT.n)

        p.addModule('hk_mgt', 'I_top_dmx_dm_clk|I_hk_mgt', 'hk_mgt', 'Soft')
        p.confineModule('hk_mgt', HK_MGT.n)

    elif modelboard == 'dm':

        # ------------------------------------------------------------------------------------------------------
        #   Mapping directive
        # ------------------------------------------------------------------------------------------------------
        p.addMappingDirective(getModels('*fir_deci*'), 'ROM', 'LUT')

        # ------------------------------------------------------------------------------------------------------
        #   Region creation
        # ------------------------------------------------------------------------------------------------------
        RESET           = Region('RESET'        , 25, 10,  1,  1)

        CLK_SQM_ADC_0   = Region('CLK_SQM_ADC_0', 30, 22,  1,  1)
        CLK_SQM_ADC_1   = Region('CLK_SQM_ADC_1', 41,  2,  1,  1)
        CLK_SQM_ADC_2   = Region('CLK_SQM_ADC_2', 13,  2,  1,  1)
        CLK_SQM_ADC_3   = Region('CLK_SQM_ADC_3',  8, 22,  1,  1)

        SQM_ADC_0       = Region('SQM_ADC_0'    , 34, 18,  1,  3)
        SQM_ADC_1       = Region('SQM_ADC_1'    , 34,  4,  1,  3)
        SQM_ADC_2       = Region('SQM_ADC_2'    , 13,  4,  1,  3)
        SQM_ADC_3       = Region('SQM_ADC_3'    , 17, 18,  1,  3)

        ERR_AVERAGE_0   = Region('ERR_AVERAGE_0', 35, 18,  1,  3)
        ERR_AVERAGE_1   = Region('ERR_AVERAGE_1', 33,  4,  1,  3)
        ERR_AVERAGE_2   = Region('ERR_AVERAGE_2', 12,  6,  1,  3)
        ERR_AVERAGE_3   = Region('ERR_AVERAGE_3', 16, 18,  1,  3)

        SQA_UND_SMP_0   = Region('SQA_UND_SMP_0', 36, 14,  6,  5)
        SQA_UND_SMP_1   = Region('SQA_UND_SMP_1', 28,  6,  6,  5)
        SQA_UND_SMP_2   = Region('SQA_UND_SMP_2',  6,  6,  6,  5)
        SQA_UND_SMP_3   = Region('SQA_UND_SMP_3', 14, 12,  6,  5)

        ERR_PROC_0      = Region('ERR_PROC_0',    34,  8,  5,  5)
        ERR_PROC_1      = Region('ERR_PROC_1',    29, 12,  5,  5)
        ERR_PROC_2      = Region('ERR_PROC_2',     7, 12,  5,  5)
        ERR_PROC_3      = Region('ERR_PROC_3',    15,  6,  5,  5)

        RELOCK_0        = Region('RELOCK_0',      39,  8,  2,  3)
        RELOCK_1        = Region('RELOCK_1',      34, 14,  2,  3)
        RELOCK_2        = Region('RELOCK_2',       5, 14,  2,  3)
        RELOCK_3        = Region('RELOCK_3',      20,  4,  2,  3)

        SQM_FBK_0       = Region('SQM_FBK_0'    , 37,  4,  2,  3)
#        SQM_FBK_1       = Region('SQM_FBK_1'    , 27, 14,  2,  5)
        SQM_FBK_2       = Region('SQM_FBK_2'    , 12, 16,  2,  3)
        SQM_FBK_3       = Region('SQM_FBK_3'    , 16,  4,  2,  3)

        SQM_ADC_PWDN_0  = Region('SQM_ADC_PWD_0', 24,  2,  1,  1)
        SQM_ADC_PWDN_1  = Region('SQM_ADC_PWD_1', 24,  2,  1,  1)
        SQM_ADC_PWDN_2  = Region('SQM_ADC_PWD_2', 24,  2,  1,  1)
        SQM_ADC_PWDN_3  = Region('SQM_ADC_PWD_3', 24,  2,  1,  1)

        CLK_SQM_DAC_0   = Region('CLK_SQM_DAC_0', 35,  2,  1,  1)
        CLK_SQM_DAC_1   = Region('CLK_SQM_DAC_1', 22, 22,  1,  1)
        CLK_SQM_DAC_2   = Region('CLK_SQM_DAC_2', 14, 22,  1,  1)
        CLK_SQM_DAC_3   = Region('CLK_SQM_DAC_3', 19,  2,  1,  1)

        SQM_DAC_0       = Region('SQM_DAC_0'    , 36,  4,  1,  3)
        SQM_DAC_1       = Region('SQM_DAC_1'    , 26, 18,  1,  3)
        SQM_DAC_2       = Region('SQM_DAC_2'    , 14, 18,  1,  3)
        SQM_DAC_3       = Region('SQM_DAC_3'    , 15,  4,  1,  3)

        SQM_DAC_PLS_0   = Region('SQM_DAC_PLS_0', 36,  2,  1,  3)
        SQM_DAC_PLS_1   = Region('SQM_DAC_PLS_1', 26, 20,  1,  3)
        SQM_DAC_PLS_2   = Region('SQM_DAC_PLS_2', 14, 20,  1,  3)
        SQM_DAC_PLS_3   = Region('SQM_DAC_PLS_3', 15,  2,  1,  3)

        SQM_DAC_SLEEP_0 = Region('SQM_DAC_SLP_0', 48,  6,  1,  1)
        SQM_DAC_SLEEP_1 = Region('SQM_DAC_SLP_1', 48,  2,  1,  1)
        SQM_DAC_SLEEP_2 = Region('SQM_DAC_SLP_2',  1,  2,  1,  1)
        SQM_DAC_SLEEP_3 = Region('SQM_DAC_SLP_3',  1,  2,  1,  1)

        SQA_DAC_0       = Region('SQA_DAC_0'    , 47,  6,  2,  1)
        SQA_DAC_1       = Region('SQA_DAC_1'    , 47,  2,  2,  1)
        SQA_DAC_2       = Region('SQA_DAC_2'    ,  1,  6,  2,  1)
        SQA_DAC_3       = Region('SQA_DAC_3'    ,  1,  2,  2,  1)

        SQA_FBK_0       = Region('SQA_FBK_0'    , 41,  6,  7,  5)
        SQA_FBK_1       = Region('SQA_FBK_1'    , 41,  2,  7,  5)
        SQA_FBK_2       = Region('SQA_FBK_2'    ,  1,  6,  7,  5)
        SQA_FBK_3       = Region('SQA_FBK_3'    ,  1,  2,  7,  5)

        EP_CMD          = Region('EP_CMD'       , 33, 18,  1,  1)
        REGISTER_MGT    = Region('REGISTER_MGT' , 20,  8,  8, 10)

        SCIENCE_MGT     = Region('SCIENCE_MGT'  , 36, 18,  2,  2)

        # ------------------------------------------------------------------------------------------------------
        #   Reset
        # ------------------------------------------------------------------------------------------------------
        p.addModule('rst_gen(XFC92C2C2)', 'I_rst_clk_mgt|I_rst', 'rst', 'Soft')
        p.addModule('rst_gen(X0FAADB23)', 'I_rst_clk_mgt|I_rst_adc_dac', 'rst_sqm_adc_dac', 'Soft')

        p.addRegion(RESET.n, RESET.c, RESET.r, RESET.w, RESET.h, False)
        p.confineModule('rst', RESET.n)
        p.confineModule('rst_sqm_adc_dac', RESET.n)

        # ------------------------------------------------------------------------------------------------------
        #   SQUID MUX ADC clocks constraints
        # ------------------------------------------------------------------------------------------------------
        p.constrainPath(['I_rst_clk_mgt|G_column_mgt[0].I_cmd_ck_adc|o_cmd_ck_reg'],['I_rst_clk_mgt|G_column_mgt[0].I_sqm_adc|cmd_ck_r_reg[0]'], 'cmd_ck_adc_0', 'Soft', CLK_SQM_ADC_0.c, CLK_SQM_ADC_0.r, CLK_SQM_ADC_0.w, CLK_SQM_ADC_0.h, 'CLK_SQM_ADC_0_bis', False)
        p.constrainPath(['I_rst_clk_mgt|G_column_mgt[1].I_cmd_ck_adc|o_cmd_ck_reg'],['I_rst_clk_mgt|G_column_mgt[1].I_sqm_adc|cmd_ck_r_reg[0]'], 'cmd_ck_adc_1', 'Soft', CLK_SQM_ADC_1.c, CLK_SQM_ADC_1.r, CLK_SQM_ADC_1.w, CLK_SQM_ADC_1.h, 'CLK_SQM_ADC_1_bis', False)
        p.constrainPath(['I_rst_clk_mgt|G_column_mgt[2].I_cmd_ck_adc|o_cmd_ck_reg'],['I_rst_clk_mgt|G_column_mgt[2].I_sqm_adc|cmd_ck_r_reg[0]'], 'cmd_ck_adc_2', 'Soft', CLK_SQM_ADC_2.c, CLK_SQM_ADC_2.r, CLK_SQM_ADC_2.w, CLK_SQM_ADC_2.h, 'CLK_SQM_ADC_2_bis', False)
        p.constrainPath(['I_rst_clk_mgt|G_column_mgt[3].I_cmd_ck_adc|o_cmd_ck_reg'],['I_rst_clk_mgt|G_column_mgt[3].I_sqm_adc|cmd_ck_r_reg[0]'], 'cmd_ck_adc_3', 'Soft', CLK_SQM_ADC_3.c, CLK_SQM_ADC_3.r, CLK_SQM_ADC_3.w, CLK_SQM_ADC_3.h, 'CLK_SQM_ADC_3_bis', False)

        p.addModule('im_ck(X369A4EF0)', 'I_rst_clk_mgt|G_column_mgt[0].I_sqm_adc', 'ck_adc_0', 'Soft')
        p.addModule('im_ck(X369A4EF0)', 'I_rst_clk_mgt|G_column_mgt[1].I_sqm_adc', 'ck_adc_1', 'Soft')
        p.addModule('im_ck(X369A4EF0)', 'I_rst_clk_mgt|G_column_mgt[2].I_sqm_adc', 'ck_adc_2', 'Soft')
        p.addModule('im_ck(X369A4EF0)', 'I_rst_clk_mgt|G_column_mgt[3].I_sqm_adc', 'ck_adc_3', 'Soft')

        p.addRegion(CLK_SQM_ADC_0.n, CLK_SQM_ADC_0.c, CLK_SQM_ADC_0.r, CLK_SQM_ADC_0.w, CLK_SQM_ADC_0.h, False)
        p.addRegion(CLK_SQM_ADC_1.n, CLK_SQM_ADC_1.c, CLK_SQM_ADC_1.r, CLK_SQM_ADC_1.w, CLK_SQM_ADC_1.h, False)
        p.addRegion(CLK_SQM_ADC_2.n, CLK_SQM_ADC_2.c, CLK_SQM_ADC_2.r, CLK_SQM_ADC_2.w, CLK_SQM_ADC_2.h, False)
        p.addRegion(CLK_SQM_ADC_3.n, CLK_SQM_ADC_3.c, CLK_SQM_ADC_3.r, CLK_SQM_ADC_3.w, CLK_SQM_ADC_3.h, False)

        p.confineModule('ck_adc_0', CLK_SQM_ADC_0.n)
        p.confineModule('ck_adc_1', CLK_SQM_ADC_1.n)
        p.confineModule('ck_adc_2', CLK_SQM_ADC_2.n)
        p.confineModule('ck_adc_3', CLK_SQM_ADC_3.n)

        # ------------------------------------------------------------------------------------------------------
        #   SQUID MUX ADC management constraints
        # ------------------------------------------------------------------------------------------------------
        p.constrainPath(['I_rst_clk_mgt|G_column_mgt[0].I_cmd_ck_adc|cmd_ck_sleep_reg'],['I_rst_clk_mgt|G_column_mgt[0].I_cmd_ck_adc|o_cmd_ck_sleep_reg'], 'adc_pwdn_0', 'Soft', SQM_ADC_PWDN_0.c, SQM_ADC_PWDN_0.r, SQM_ADC_PWDN_0.w, SQM_ADC_PWDN_0.h, SQM_ADC_PWDN_0.n, False)
        p.constrainPath(['I_rst_clk_mgt|G_column_mgt[1].I_cmd_ck_adc|cmd_ck_sleep_reg'],['I_rst_clk_mgt|G_column_mgt[1].I_cmd_ck_adc|o_cmd_ck_sleep_reg'], 'adc_pwdn_1', 'Soft', SQM_ADC_PWDN_1.c, SQM_ADC_PWDN_1.r, SQM_ADC_PWDN_1.w, SQM_ADC_PWDN_1.h, SQM_ADC_PWDN_1.n, False)
        p.constrainPath(['I_rst_clk_mgt|G_column_mgt[2].I_cmd_ck_adc|cmd_ck_sleep_reg'],['I_rst_clk_mgt|G_column_mgt[2].I_cmd_ck_adc|o_cmd_ck_sleep_reg'], 'adc_pwdn_2', 'Soft', SQM_ADC_PWDN_2.c, SQM_ADC_PWDN_2.r, SQM_ADC_PWDN_2.w, SQM_ADC_PWDN_2.h, SQM_ADC_PWDN_2.n, False)
        p.constrainPath(['I_rst_clk_mgt|G_column_mgt[3].I_cmd_ck_adc|cmd_ck_sleep_reg'],['I_rst_clk_mgt|G_column_mgt[3].I_cmd_ck_adc|o_cmd_ck_sleep_reg'], 'adc_pwdn_3', 'Soft', SQM_ADC_PWDN_3.c, SQM_ADC_PWDN_3.r, SQM_ADC_PWDN_3.w, SQM_ADC_PWDN_3.h, SQM_ADC_PWDN_3.n, False)

        p.addModule('squid_adc_mgt', 'G_column_mgt[0].I_squid_adc_mgt', 'squid_adc_mgt_0', 'Soft')
        p.addModule('squid_adc_mgt', 'G_column_mgt[1].I_squid_adc_mgt', 'squid_adc_mgt_1', 'Soft')
        p.addModule('squid_adc_mgt', 'G_column_mgt[2].I_squid_adc_mgt', 'squid_adc_mgt_2', 'Soft')
        p.addModule('squid_adc_mgt', 'G_column_mgt[3].I_squid_adc_mgt', 'squid_adc_mgt_3', 'Soft')

        p.addRegion(SQM_ADC_0.n, SQM_ADC_0.c, SQM_ADC_0.r, SQM_ADC_0.w, SQM_ADC_0.h, False)
        p.addRegion(SQM_ADC_1.n, SQM_ADC_1.c, SQM_ADC_1.r, SQM_ADC_1.w, SQM_ADC_1.h, False)
        p.addRegion(SQM_ADC_2.n, SQM_ADC_2.c, SQM_ADC_2.r, SQM_ADC_2.w, SQM_ADC_2.h, False)
        p.addRegion(SQM_ADC_3.n, SQM_ADC_3.c, SQM_ADC_3.r, SQM_ADC_3.w, SQM_ADC_3.h, False)

        p.confineModule('squid_adc_mgt_0', SQM_ADC_0.n)
        p.confineModule('squid_adc_mgt_1', SQM_ADC_1.n)
        p.confineModule('squid_adc_mgt_2', SQM_ADC_2.n)
        p.confineModule('squid_adc_mgt_3', SQM_ADC_3.n)

        # ------------------------------------------------------------------------------------------------------
        #   SQUID MUX DAC clocks constraints
        # ------------------------------------------------------------------------------------------------------
        p.constrainPath(['I_rst_clk_mgt|G_column_mgt[0].I_cmd_ck_sqm_dac|o_cmd_ck_reg'],['I_rst_clk_mgt|G_column_mgt[0].I_sqm_dac_out|cmd_ck_r_reg[0]'], 'cmd_ck_dac_0', 'Soft', CLK_SQM_DAC_0.c, CLK_SQM_DAC_0.r, CLK_SQM_DAC_0.w, CLK_SQM_DAC_0.h, 'CLK_SQM_DAC_0_bis', False)
        p.constrainPath(['I_rst_clk_mgt|G_column_mgt[1].I_cmd_ck_sqm_dac|o_cmd_ck_reg'],['I_rst_clk_mgt|G_column_mgt[1].I_sqm_dac_out|cmd_ck_r_reg[0]'], 'cmd_ck_dac_1', 'Soft', CLK_SQM_DAC_1.c, CLK_SQM_DAC_1.r, CLK_SQM_DAC_1.w, CLK_SQM_DAC_1.h, 'CLK_SQM_DAC_1_bis', False)
        p.constrainPath(['I_rst_clk_mgt|G_column_mgt[2].I_cmd_ck_sqm_dac|o_cmd_ck_reg'],['I_rst_clk_mgt|G_column_mgt[2].I_sqm_dac_out|cmd_ck_r_reg[0]'], 'cmd_ck_dac_2', 'Soft', CLK_SQM_DAC_2.c, CLK_SQM_DAC_2.r, CLK_SQM_DAC_2.w, CLK_SQM_DAC_2.h, 'CLK_SQM_DAC_2_bis', False)
        p.constrainPath(['I_rst_clk_mgt|G_column_mgt[3].I_cmd_ck_sqm_dac|o_cmd_ck_reg'],['I_rst_clk_mgt|G_column_mgt[3].I_sqm_dac_out|cmd_ck_r_reg[0]'], 'cmd_ck_dac_3', 'Soft', CLK_SQM_DAC_3.c, CLK_SQM_DAC_3.r, CLK_SQM_DAC_3.w, CLK_SQM_DAC_3.h, 'CLK_SQM_DAC_3_bis', False)

        p.addModule('im_ck(X2C9B091B)', 'I_rst_clk_mgt|G_column_mgt[0].I_sqm_dac_out', 'squid_dac_mgt_0', 'Soft')
        p.addModule('im_ck(X2C9B091B)', 'I_rst_clk_mgt|G_column_mgt[1].I_sqm_dac_out', 'squid_dac_mgt_1', 'Soft')
        p.addModule('im_ck(X2C9B091B)', 'I_rst_clk_mgt|G_column_mgt[2].I_sqm_dac_out', 'squid_dac_mgt_2', 'Soft')
        p.addModule('im_ck(X2C9B091B)', 'I_rst_clk_mgt|G_column_mgt[3].I_sqm_dac_out', 'squid_dac_mgt_3', 'Soft')

        p.addRegion(CLK_SQM_DAC_0.n, CLK_SQM_DAC_0.c, CLK_SQM_DAC_0.r, CLK_SQM_DAC_0.w, CLK_SQM_DAC_0.h, False)
        p.addRegion(CLK_SQM_DAC_1.n, CLK_SQM_DAC_1.c, CLK_SQM_DAC_1.r, CLK_SQM_DAC_1.w, CLK_SQM_DAC_1.h, False)
        p.addRegion(CLK_SQM_DAC_2.n, CLK_SQM_DAC_2.c, CLK_SQM_DAC_2.r, CLK_SQM_DAC_2.w, CLK_SQM_DAC_2.h, False)
        p.addRegion(CLK_SQM_DAC_3.n, CLK_SQM_DAC_3.c, CLK_SQM_DAC_3.r, CLK_SQM_DAC_3.w, CLK_SQM_DAC_3.h, False)

        p.confineModule('squid_dac_mgt_0', CLK_SQM_DAC_0.n)
        p.confineModule('squid_dac_mgt_1', CLK_SQM_DAC_1.n)
        p.confineModule('squid_dac_mgt_2', CLK_SQM_DAC_2.n)
        p.confineModule('squid_dac_mgt_3', CLK_SQM_DAC_3.n)

        # ------------------------------------------------------------------------------------------------------
        #   SQUID MUX DAC management constraints
        # ------------------------------------------------------------------------------------------------------
        p.constrainPath(['I_rst_clk_mgt|G_column_mgt[0].I_cmd_ck_sqm_dac|cmd_ck_sleep_reg'],['I_rst_clk_mgt|G_column_mgt[0].I_cmd_ck_sqm_dac|o_cmd_ck_sleep_reg'], 'dac_sleep_0', 'Soft', SQM_DAC_SLEEP_0.c, SQM_DAC_SLEEP_0.r, SQM_DAC_SLEEP_0.w, SQM_DAC_SLEEP_0.h, SQM_DAC_SLEEP_0.n, False)
        p.constrainPath(['I_rst_clk_mgt|G_column_mgt[1].I_cmd_ck_sqm_dac|cmd_ck_sleep_reg'],['I_rst_clk_mgt|G_column_mgt[1].I_cmd_ck_sqm_dac|o_cmd_ck_sleep_reg'], 'dac_sleep_1', 'Soft', SQM_DAC_SLEEP_1.c, SQM_DAC_SLEEP_1.r, SQM_DAC_SLEEP_1.w, SQM_DAC_SLEEP_1.h, SQM_DAC_SLEEP_1.n, False)
        p.constrainPath(['I_rst_clk_mgt|G_column_mgt[2].I_cmd_ck_sqm_dac|cmd_ck_sleep_reg'],['I_rst_clk_mgt|G_column_mgt[2].I_cmd_ck_sqm_dac|o_cmd_ck_sleep_reg'], 'dac_sleep_2', 'Soft', SQM_DAC_SLEEP_2.c, SQM_DAC_SLEEP_2.r, SQM_DAC_SLEEP_2.w, SQM_DAC_SLEEP_2.h, SQM_DAC_SLEEP_2.n, False)
        p.constrainPath(['I_rst_clk_mgt|G_column_mgt[3].I_cmd_ck_sqm_dac|cmd_ck_sleep_reg'],['I_rst_clk_mgt|G_column_mgt[3].I_cmd_ck_sqm_dac|o_cmd_ck_sleep_reg'], 'dac_sleep_3', 'Soft', SQM_DAC_SLEEP_3.c, SQM_DAC_SLEEP_3.r, SQM_DAC_SLEEP_3.w, SQM_DAC_SLEEP_3.h, SQM_DAC_SLEEP_3.n, False)

        p.addModule('pulse_shaping(X47E1BBE6)', 'G_column_mgt[0].I_sqm_dac_mgt|I_pulse_shaping', 'sqm_dac_pls_mgt_0', 'Soft')
        p.addModule('pulse_shaping(XEECAB54F)', 'G_column_mgt[1].I_sqm_dac_mgt|I_pulse_shaping', 'sqm_dac_pls_mgt_1', 'Soft')
        p.addModule('pulse_shaping(XEECAB54F)', 'G_column_mgt[2].I_sqm_dac_mgt|I_pulse_shaping', 'sqm_dac_pls_mgt_2', 'Soft')
        p.addModule('pulse_shaping(X47E1BBE6)', 'G_column_mgt[3].I_sqm_dac_mgt|I_pulse_shaping', 'sqm_dac_pls_mgt_3', 'Soft')

        p.addRegion(SQM_DAC_PLS_0.n, SQM_DAC_PLS_0.c, SQM_DAC_PLS_0.r, SQM_DAC_PLS_0.w, SQM_DAC_PLS_0.h, False)
        p.addRegion(SQM_DAC_PLS_1.n, SQM_DAC_PLS_1.c, SQM_DAC_PLS_1.r, SQM_DAC_PLS_1.w, SQM_DAC_PLS_1.h, False)
        p.addRegion(SQM_DAC_PLS_2.n, SQM_DAC_PLS_2.c, SQM_DAC_PLS_2.r, SQM_DAC_PLS_2.w, SQM_DAC_PLS_2.h, False)
        p.addRegion(SQM_DAC_PLS_3.n, SQM_DAC_PLS_3.c, SQM_DAC_PLS_3.r, SQM_DAC_PLS_3.w, SQM_DAC_PLS_3.h, False)

        p.confineModule('sqm_dac_pls_mgt_0', SQM_DAC_PLS_0.n)
        p.confineModule('sqm_dac_pls_mgt_1', SQM_DAC_PLS_1.n)
        p.confineModule('sqm_dac_pls_mgt_2', SQM_DAC_PLS_2.n)
        p.confineModule('sqm_dac_pls_mgt_3', SQM_DAC_PLS_3.n)

        p.addModule('sqm_dac_mgt(X0097C298)', 'G_column_mgt[0].I_sqm_dac_mgt', 'sqm_dac_mgt_0', 'Soft')
        p.addModule('sqm_dac_mgt(XECC18118)', 'G_column_mgt[1].I_sqm_dac_mgt', 'sqm_dac_mgt_1', 'Soft')
        p.addModule('sqm_dac_mgt(XECC18118)', 'G_column_mgt[2].I_sqm_dac_mgt', 'sqm_dac_mgt_2', 'Soft')
        p.addModule('sqm_dac_mgt(X0097C298)', 'G_column_mgt[3].I_sqm_dac_mgt', 'sqm_dac_mgt_3', 'Soft')

        p.addRegion(SQM_DAC_0.n, SQM_DAC_0.c, SQM_DAC_0.r, SQM_DAC_0.w, SQM_DAC_0.h, False)
        p.addRegion(SQM_DAC_1.n, SQM_DAC_1.c, SQM_DAC_1.r, SQM_DAC_1.w, SQM_DAC_1.h, False)
        p.addRegion(SQM_DAC_2.n, SQM_DAC_2.c, SQM_DAC_2.r, SQM_DAC_2.w, SQM_DAC_2.h, False)
        p.addRegion(SQM_DAC_3.n, SQM_DAC_3.c, SQM_DAC_3.r, SQM_DAC_3.w, SQM_DAC_3.h, False)

        p.confineModule('sqm_dac_mgt_0', SQM_DAC_0.n)
        p.confineModule('sqm_dac_mgt_1', SQM_DAC_1.n)
        p.confineModule('sqm_dac_mgt_2', SQM_DAC_2.n)
        p.confineModule('sqm_dac_mgt_3', SQM_DAC_3.n)

        # ------------------------------------------------------------------------------------------------------
        #   SQUID AMP DAC management constraints
        # ------------------------------------------------------------------------------------------------------
        p.addModule('sqa_dac_mgt', 'G_column_mgt[0].I_sqa_dac_mgt', 'sqa_dac_mgt_0', 'Soft')
        p.addModule('sqa_dac_mgt', 'G_column_mgt[1].I_sqa_dac_mgt', 'sqa_dac_mgt_1', 'Soft')
        p.addModule('sqa_dac_mgt', 'G_column_mgt[2].I_sqa_dac_mgt', 'sqa_dac_mgt_2', 'Soft')
        p.addModule('sqa_dac_mgt', 'G_column_mgt[3].I_sqa_dac_mgt', 'sqa_dac_mgt_3', 'Soft')

        p.addRegion(SQA_DAC_0.n, SQA_DAC_0.c, SQA_DAC_0.r, SQA_DAC_0.w, SQA_DAC_0.h, False)
        p.addRegion(SQA_DAC_1.n, SQA_DAC_1.c, SQA_DAC_1.r, SQA_DAC_1.w, SQA_DAC_1.h, False)
        p.addRegion(SQA_DAC_2.n, SQA_DAC_2.c, SQA_DAC_2.r, SQA_DAC_2.w, SQA_DAC_2.h, False)
        p.addRegion(SQA_DAC_3.n, SQA_DAC_3.c, SQA_DAC_3.r, SQA_DAC_3.w, SQA_DAC_3.h, False)

        p.confineModule('sqa_dac_mgt_0', SQA_DAC_0.n)
        p.confineModule('sqa_dac_mgt_1', SQA_DAC_1.n)
        p.confineModule('sqa_dac_mgt_2', SQA_DAC_2.n)
        p.confineModule('sqa_dac_mgt_3', SQA_DAC_3.n)

        p.addModule('sqa_fbk_mgt', 'G_column_mgt[0].I_sqa_fbk_mgt', 'sqa_fbk_mgt_0', 'Soft')
        p.addModule('sqa_fbk_mgt', 'G_column_mgt[1].I_sqa_fbk_mgt', 'sqa_fbk_mgt_1', 'Soft')
        p.addModule('sqa_fbk_mgt', 'G_column_mgt[2].I_sqa_fbk_mgt', 'sqa_fbk_mgt_2', 'Soft')
        p.addModule('sqa_fbk_mgt', 'G_column_mgt[3].I_sqa_fbk_mgt', 'sqa_fbk_mgt_3', 'Soft')

        p.addRegion(SQA_FBK_0.n, SQA_FBK_0.c, SQA_FBK_0.r, SQA_FBK_0.w, SQA_FBK_0.h, False)
        p.addRegion(SQA_FBK_1.n, SQA_FBK_1.c, SQA_FBK_1.r, SQA_FBK_1.w, SQA_FBK_1.h, False)
        p.addRegion(SQA_FBK_2.n, SQA_FBK_2.c, SQA_FBK_2.r, SQA_FBK_2.w, SQA_FBK_2.h, False)
        p.addRegion(SQA_FBK_3.n, SQA_FBK_3.c, SQA_FBK_3.r, SQA_FBK_3.w, SQA_FBK_3.h, False)

        p.confineModule('sqa_fbk_mgt_0', SQA_FBK_0.n)
        p.confineModule('sqa_fbk_mgt_1', SQA_FBK_1.n)
        p.confineModule('sqa_fbk_mgt_2', SQA_FBK_2.n)
        p.confineModule('sqa_fbk_mgt_3', SQA_FBK_3.n)

        # ------------------------------------------------------------------------------------------------------
        #   EP SPI constraints
        # ------------------------------------------------------------------------------------------------------
        p.addModule('spi_slave(XCA4B7C09)', 'I_ep_cmd|I_spi_slave', 'ep_cmd_spi_slave', 'Soft')
        p.addRegion(EP_CMD.n, EP_CMD.c, EP_CMD.r, EP_CMD.w, EP_CMD.h, False)
        p.confineModule('ep_cmd_spi_slave', EP_CMD.n)

        p.addModule('ep_cmd', 'I_ep_cmd', 'ep_cmd', 'Soft')
        p.addRegion(REGISTER_MGT.n, REGISTER_MGT.c, REGISTER_MGT.r, REGISTER_MGT.w, REGISTER_MGT.h, False)
        p.confineModule('ep_cmd', REGISTER_MGT.n)

        # ------------------------------------------------------------------------------------------------------
        #   Science constraints
        # ------------------------------------------------------------------------------------------------------
        p.addModule('science_data_mgt',     'I_science_data_mgt', 'science_data_mgt', 'Soft')
        p.addModule('science_data_sync_ck', 'I_sc_data_sync_ck',  'science_data_sync_ck', 'Soft')

        p.addRegion(SCIENCE_MGT.n, SCIENCE_MGT.c, SCIENCE_MGT.r, SCIENCE_MGT.w, SCIENCE_MGT.h, False)
        p.confineModule('science_data_mgt',     SCIENCE_MGT.n)
        p.confineModule('science_data_sync_ck', SCIENCE_MGT.n)

        # ------------------------------------------------------------------------------------------------------
        #   Process constraints
        # ------------------------------------------------------------------------------------------------------
        p.addModule('err_average', 'G_column_mgt[0].I_squid_data_proc|I_err_average', 'err_average_0', 'Soft')
        p.addModule('err_average', 'G_column_mgt[1].I_squid_data_proc|I_err_average', 'err_average_1', 'Soft')
        p.addModule('err_average', 'G_column_mgt[2].I_squid_data_proc|I_err_average', 'err_average_2', 'Soft')
        p.addModule('err_average', 'G_column_mgt[3].I_squid_data_proc|I_err_average', 'err_average_3', 'Soft')

        p.addRegion(ERR_AVERAGE_0.n, ERR_AVERAGE_0.c, ERR_AVERAGE_0.r, ERR_AVERAGE_0.w, ERR_AVERAGE_0.h, False)
        p.addRegion(ERR_AVERAGE_1.n, ERR_AVERAGE_1.c, ERR_AVERAGE_1.r, ERR_AVERAGE_1.w, ERR_AVERAGE_1.h, False)
        p.addRegion(ERR_AVERAGE_2.n, ERR_AVERAGE_2.c, ERR_AVERAGE_2.r, ERR_AVERAGE_2.w, ERR_AVERAGE_2.h, False)
        p.addRegion(ERR_AVERAGE_3.n, ERR_AVERAGE_3.c, ERR_AVERAGE_3.r, ERR_AVERAGE_3.w, ERR_AVERAGE_3.h, False)

        p.confineModule('err_average_0', ERR_AVERAGE_0.n)
        p.confineModule('err_average_1', ERR_AVERAGE_1.n)
        p.confineModule('err_average_2', ERR_AVERAGE_2.n)
        p.confineModule('err_average_3', ERR_AVERAGE_3.n)

        p.addModule('sqa_under_samp', 'G_column_mgt[0].I_squid_data_proc|I_sqa_under_samp', 'sqa_under_samp_0', 'Soft')
        p.addModule('sqa_under_samp', 'G_column_mgt[1].I_squid_data_proc|I_sqa_under_samp', 'sqa_under_samp_1', 'Soft')
        p.addModule('sqa_under_samp', 'G_column_mgt[2].I_squid_data_proc|I_sqa_under_samp', 'sqa_under_samp_2', 'Soft')
        p.addModule('sqa_under_samp', 'G_column_mgt[3].I_squid_data_proc|I_sqa_under_samp', 'sqa_under_samp_3', 'Soft')

        p.addRegion(SQA_UND_SMP_0.n, SQA_UND_SMP_0.c, SQA_UND_SMP_0.r, SQA_UND_SMP_0.w, SQA_UND_SMP_0.h, False)
        p.addRegion(SQA_UND_SMP_1.n, SQA_UND_SMP_1.c, SQA_UND_SMP_1.r, SQA_UND_SMP_1.w, SQA_UND_SMP_1.h, False)
        p.addRegion(SQA_UND_SMP_2.n, SQA_UND_SMP_2.c, SQA_UND_SMP_2.r, SQA_UND_SMP_2.w, SQA_UND_SMP_2.h, False)
        p.addRegion(SQA_UND_SMP_3.n, SQA_UND_SMP_3.c, SQA_UND_SMP_3.r, SQA_UND_SMP_3.w, SQA_UND_SMP_3.h, False)

        p.confineModule('sqa_under_samp_0', SQA_UND_SMP_0.n)
        p.confineModule('sqa_under_samp_1', SQA_UND_SMP_1.n)
        p.confineModule('sqa_under_samp_2', SQA_UND_SMP_2.n)
        p.confineModule('sqa_under_samp_3', SQA_UND_SMP_3.n)

        p.addModule('squid_data_proc_mem', 'G_column_mgt[0].I_squid_data_proc|I_squid_data_prc_mem', 'squid_data_proc_mem_0', 'Soft')
        p.addModule('squid_data_proc_mem', 'G_column_mgt[1].I_squid_data_proc|I_squid_data_prc_mem', 'squid_data_proc_mem_1', 'Soft')
        p.addModule('squid_data_proc_mem', 'G_column_mgt[2].I_squid_data_proc|I_squid_data_prc_mem', 'squid_data_proc_mem_2', 'Soft')
        p.addModule('squid_data_proc_mem', 'G_column_mgt[3].I_squid_data_proc|I_squid_data_prc_mem', 'squid_data_proc_mem_3', 'Soft')

        p.addModule('err_proc', 'G_column_mgt[0].I_squid_data_proc|I_err_proc', 'err_proc_0', 'Soft')
        p.addModule('err_proc', 'G_column_mgt[1].I_squid_data_proc|I_err_proc', 'err_proc_1', 'Soft')
        p.addModule('err_proc', 'G_column_mgt[2].I_squid_data_proc|I_err_proc', 'err_proc_2', 'Soft')
        p.addModule('err_proc', 'G_column_mgt[3].I_squid_data_proc|I_err_proc', 'err_proc_3', 'Soft')

        p.addRegion(ERR_PROC_0.n, ERR_PROC_0.c, ERR_PROC_0.r, ERR_PROC_0.w, ERR_PROC_0.h, False)
        p.addRegion(ERR_PROC_1.n, ERR_PROC_1.c, ERR_PROC_1.r, ERR_PROC_1.w, ERR_PROC_1.h, False)
        p.addRegion(ERR_PROC_2.n, ERR_PROC_2.c, ERR_PROC_2.r, ERR_PROC_2.w, ERR_PROC_2.h, False)
        p.addRegion(ERR_PROC_3.n, ERR_PROC_3.c, ERR_PROC_3.r, ERR_PROC_3.w, ERR_PROC_3.h, False)

        p.confineModule('squid_data_proc_mem_0', ERR_PROC_0.n)
        p.confineModule('squid_data_proc_mem_1', ERR_PROC_1.n)
        p.confineModule('squid_data_proc_mem_2', ERR_PROC_2.n)
        p.confineModule('squid_data_proc_mem_3', ERR_PROC_3.n)

        p.confineModule('err_proc_0', ERR_PROC_0.n)
        p.confineModule('err_proc_1', ERR_PROC_1.n)
        p.confineModule('err_proc_2', ERR_PROC_2.n)
        p.confineModule('err_proc_3', ERR_PROC_3.n)

        p.addModule('relock', 'G_column_mgt[0].I_squid_data_proc|I_relock', 'relock_0', 'Soft')
        p.addModule('relock', 'G_column_mgt[1].I_squid_data_proc|I_relock', 'relock_1', 'Soft')
        p.addModule('relock', 'G_column_mgt[2].I_squid_data_proc|I_relock', 'relock_2', 'Soft')
        p.addModule('relock', 'G_column_mgt[3].I_squid_data_proc|I_relock', 'relock_3', 'Soft')

        p.addRegion(RELOCK_0.n, RELOCK_0.c, RELOCK_0.r, RELOCK_0.w, RELOCK_0.h, False)
        p.addRegion(RELOCK_1.n, RELOCK_1.c, RELOCK_1.r, RELOCK_1.w, RELOCK_1.h, False)
        p.addRegion(RELOCK_2.n, RELOCK_2.c, RELOCK_2.r, RELOCK_2.w, RELOCK_2.h, False)
        p.addRegion(RELOCK_3.n, RELOCK_3.c, RELOCK_3.r, RELOCK_3.w, RELOCK_3.h, False)

        p.confineModule('relock_0', RELOCK_0.n)
        p.confineModule('relock_1', RELOCK_1.n)
        p.confineModule('relock_2', RELOCK_2.n)
        p.confineModule('relock_3', RELOCK_3.n)

        p.addModule('sqm_fbk_mgt', 'G_column_mgt[0].I_sqm_fbk_mgt', 'sqm_fbk_mgt_0', 'Soft')
#        p.addModule('sqm_fbk_mgt', 'G_column_mgt[1].I_sqm_fbk_mgt', 'sqm_fbk_mgt_1', 'Soft')
        p.addModule('sqm_fbk_mgt', 'G_column_mgt[2].I_sqm_fbk_mgt', 'sqm_fbk_mgt_2', 'Soft')
        p.addModule('sqm_fbk_mgt', 'G_column_mgt[3].I_sqm_fbk_mgt', 'sqm_fbk_mgt_3', 'Soft')

        p.addRegion(SQM_FBK_0.n, SQM_FBK_0.c, SQM_FBK_0.r, SQM_FBK_0.w, SQM_FBK_0.h, False)
#        p.addRegion(SQM_FBK_1.n, SQM_FBK_1.c, SQM_FBK_1.r, SQM_FBK_1.w, SQM_FBK_1.h, False)
        p.addRegion(SQM_FBK_2.n, SQM_FBK_2.c, SQM_FBK_2.r, SQM_FBK_2.w, SQM_FBK_2.h, False)
        p.addRegion(SQM_FBK_3.n, SQM_FBK_3.c, SQM_FBK_3.r, SQM_FBK_3.w, SQM_FBK_3.h, False)

        p.confineModule('sqm_fbk_mgt_0', SQM_FBK_0.n)
#        p.confineModule('sqm_fbk_mgt_1', SQM_FBK_1.n)
        p.confineModule('sqm_fbk_mgt_2', SQM_FBK_2.n)
        p.confineModule('sqm_fbk_mgt_3', SQM_FBK_3.n)

        # ------------------------------------------------------------------------------------------------------
        #   Internal constraints
        # ------------------------------------------------------------------------------------------------------
        p.addModule('register_mgt', 'I_register_mgt', 'register_mgt', 'Soft')
        p.confineModule('register_mgt', REGISTER_MGT.n)

def placing_constraints(p,modelboard):
    if   modelboard == 'dk':

        # ------------------------------------------------------------------------------------------------------
        #   Mapping directive
        # ------------------------------------------------------------------------------------------------------
        p.injectLowskew('rst')
        p.injectLowskew('rst_sqm_adc_dac')
        p.addLocation('I_top_dmx_dm_clk|I_rst_clk_mgt|rst_sqm_adc_dac_lc_reg','TILE[27x2]')
        p.addLocation('I_top_dmx_dm_clk|I_rst_clk_mgt|o_science_data_ena_reg','TILE[27x2]')

    elif modelboard == 'dm':

        # ------------------------------------------------------------------------------------------------------
        #   WFG location
        # ------------------------------------------------------------------------------------------------------
        p.addLocation('I_rst_clk_mgt|I_pll|I_wfg_clk','CKG3.WFG_C1')
        p.addLocation('I_rst_clk_mgt|I_pll|I_wfg_clk_adc_dac','CKG3.WFG_C2')
        p.addLocation('I_rst_clk_mgt|I_pll|I_wfg_clk_90','CKG3.WFG_C3')
        p.addLocation('I_rst_clk_mgt|I_pll|I_wfg_clk_adc_dac_90','CKG3.WFG_C4')
        p.addLocation('I_rst_clk_mgt|I_pll|I_wfg_clk_adc_out','CKG3.WFG_M1')
        p.addLocation('I_rst_clk_mgt|I_pll|I_wfg_clk_dac_out','CKG3.WFG_M2')
        p.addLocation('I_rst_clk_mgt|I_pll|I_wfg_clk_sync_ref','CKG3.WFG_M3')

        # ------------------------------------------------------------------------------------------------------
        #   Mapping directive
        # ------------------------------------------------------------------------------------------------------
        p.rejectLowskew('*G_column_mgt[0].I_squid_adc_mgt|rst_sqm_adc_dac_lc*')
        p.rejectLowskew('*G_column_mgt[1].I_squid_adc_mgt|rst_sqm_adc_dac_lc*')
        p.rejectLowskew('*G_column_mgt[2].I_squid_adc_mgt|rst_sqm_adc_dac_lc*')
        p.rejectLowskew('*G_column_mgt[3].I_squid_adc_mgt|rst_sqm_adc_dac_lc*')
        p.rejectLowskew('*G_column_mgt[0].I_sqm_dac_mgt|rst_sqm_adc_dac_lc*')
        p.rejectLowskew('*G_column_mgt[1].I_sqm_dac_mgt|rst_sqm_adc_dac_lc*')
        p.rejectLowskew('*G_column_mgt[2].I_sqm_dac_mgt|rst_sqm_adc_dac_lc*')
        p.rejectLowskew('*G_column_mgt[3].I_sqm_dac_mgt|rst_sqm_adc_dac_lc*')
        p.rejectLowskew('*G_column_mgt[0].I_sqa_dac_mgt|rst_sqm_adc_dac_lc*')
        p.rejectLowskew('*G_column_mgt[1].I_sqa_dac_mgt|rst_sqm_adc_dac_lc*')
        p.rejectLowskew('*G_column_mgt[2].I_sqa_dac_mgt|rst_sqm_adc_dac_lc*')
        p.rejectLowskew('*G_column_mgt[3].I_sqa_dac_mgt|rst_sqm_adc_dac_lc*')
        p.injectLowskew('rst')
        p.injectLowskew('rst_sqm_adc_dac')
        p.addLocation('I_rst_clk_mgt|rst_sqm_adc_dac_lc_reg','TILE[36x18]')
        p.addLocation('I_rst_clk_mgt|o_science_data_ena_reg','TILE[36x18]')

def routing_constraints(p,modelboard):
    print("No routing common constraints")

def add_constraints(p,modelboard,step):
    if step == "Synthesize":
        synthesis_constraints(p,modelboard)
    elif step == "Place":
        placing_constraints(p,modelboard)
    elif step == "Route":
        routing_constraints(p,modelboard)
