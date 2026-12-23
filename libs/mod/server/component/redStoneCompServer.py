# -*- coding: utf-8 -*-


from mod.common.component.baseComponent import BaseComponent
from typing import Tuple


class RedStoneComponentServer(BaseComponent):
    def GetStrength(self, pos, dimensionId=-1):
        # type: (Tuple[float, float, float], int) -> int
        """
        获取某个坐标的红石信号强度
        """
        pass

    def SetRedstoneSourceStrength(self, dimensionId, pos, strength):
        # type: (int, Tuple[float, float, float], int) -> bool
        """
        设置指定维度某个netease红石源方块的红石输出强度。红石源方块指在方块定义json中添加了netease:redstone组件且type设为producer的自定义方块
        """
        pass

    def GetBlockPoweredState(self, pos, dimensionId):
        # type: (Tuple[float, float, float], int) -> int
        """
        获取某个坐标方块的充能状态
        """
        pass

