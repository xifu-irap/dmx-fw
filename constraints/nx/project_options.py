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
#    @file                   project_options.py
# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#    @details                Nx options
# ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

def add_options(p,timing_driven,seed):
    p.setOptions({
        'AllowBlackBox'                         : 'No',
        'AllowCascadedGCK'                      : 'No',
        'AllowClockPadToAllCkg'                 : 'No',
        'AllowUnconfiguredIOs'                  : 'No',
        'Autosave'                              : 'Yes',
        'BypassingEffort'                       : 'Medium',
        'BypassMapping'                         : 'No',
        'Clustering'                            : 'No',
        'CongestionEffort'                      : 'High',
        'DefaultAddMapping'                     : 'AUTO',
        'DefaultFSMEncoding'                    : 'OneHot',
        'DefaultLessThanMapping'                : 'AUTO',
        'DefaultMultMapping'                    : 'AUTO',
        'DefaultRAMMapping'                     : 'AUTO',
        'DefaultROMMapping'                     : 'AUTO',
        'DensityEffort'                         : 'High',
        'DummyFrames'                           : '0',
        'Dynamic'                               : 'Yes',
        'ExportPlacementAuto'                   : 'No',
        'FullyConfiguredBitstream'              : 'No',
        'GenerateCMIC'                          : 'No',
        'IgnoreRAMFlashClear'                   : 'No',
        'ManageUnconnectedOutputs'              : 'Error',
        'ManageUndrivenSignals'                 : 'Error',
        'MappingEffort'                         : 'High',
        'OptimizationApproval'                  : 'No',
        'OptimizingCYLUTEffort'                 : 'Low',
        'OptimizingEffort'                      : 'Low',
        'PolishingEffort'                       : 'Medium',
        'PostBypassingEffort'                   : 'Low',
        'RAMAlternateForm'                      : 'Yes',
        'ReadyOffWithSoftReset'                 : 'No',
        'RepairAsynchronousReadPort'            : 'No',
        'RepairUninitializedLoopedDFF'          : 'No',
        'ReplicationApproval'                   : 'Yes',
        'RoutingEffort'                         : 'High',
        'SaveTiming'                            : 'No',
        'Seed'                                  : seed,
        'SharingEffort'                         : 'Medium',
        'SharingFanout'                         : '30',
        'SimplifyRegions'                       : 'Yes',
        'SimplifyVirtualPin'                    : 'Low',
        'SystemOutputDriven'                    : 'Yes',
        'TimingDriven'                          : timing_driven,
        'TimingEffort'                          : 'High',
        'TimingSlackEffort'                     : 'High',
        'UnusedPads'                            : 'Floating',
        'UseVirtualPin'                         : 'No',
        'VariantRepairSynthesis'                : 'No',
        'VerificAllowAnyRAMInLoop'              : 'Yes',
        'VerificBalanceTiming'                  : 'No',
        'VerificDisableVHDLAssertionChecking'   : 'Yes',
        'VerificEliminateCommonSubexpressions'  : 'No',
        'VerificOperatorOptimization'           : 'No',
        'VerificPropagateConstants'             : 'No',
        'VerificRemoveDanglingLogic'            : 'No',
        'VerificResourceSharing'                : 'No'
        })
