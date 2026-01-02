# src/piston/position.py
from typing import Union
from numbers import Real
import re

_TILDE_COORD_RE = re.compile(r"^~(?:[+-]?\d+(?:\.\d+)?)?$")
_CARET_COORD_RE = re.compile(r"^\^(?:[+-]?\d+(?:\.\d+)?)?$")

def _is_tilde_relative_coord(x: str) -> bool:
    x = x.strip()
    return bool(_TILDE_COORD_RE.match(x))

def _is_caret_relative_coord(x: str) -> bool:
    x = x.strip()
    return bool(_CARET_COORD_RE.match(x))

class Position(object):
    def __init__(self, x: Union[str, Real, int, float], 
                 y: Union[str, Real, int, float], 
                 z: Union[str, Real, int, float]) -> None:
        
        if not isinstance(x, (str, Real)):      raise TypeError(f"x must be a str or number, but got {type(x).__name__}.")
        if not isinstance(y, (str, Real)):      raise TypeError(f"y must be a str or number, but got {type(y).__name__}.")
        if not isinstance(z, (str, Real)):      raise TypeError(f"z must be a str or number, but got {type(z).__name__}.")
        
        if isinstance(x, str) and isinstance(y, str) and isinstance(z, str):
            if _is_caret_relative_coord(x) and \
               _is_caret_relative_coord(y) and \
               _is_caret_relative_coord(z):
                   self.x, self.y, self.z = x, y, z
                   return
            
            if _is_tilde_relative_coord(x) and \
               _is_tilde_relative_coord(y) and \
               _is_tilde_relative_coord(z):
                   self.x, self.y, self.z = x, y, z
                   return
            
            raise ValueError(f"relative param must be ~[number] or ^[number], and if choose to use ^[number], you have to keep all params to be ^[number].")

        if isinstance(x, str):
            if _is_caret_relative_coord(x):     raise ValueError(f"if you choose to use ^[number], you have to keep all params to be ^[number].")
            if not _is_tilde_relative_coord(x):     raise ValueError(f"relative param must be ~[number] or ^[number].")

        if isinstance(y, str):
            if _is_caret_relative_coord(y):     raise ValueError(f"if you choose to use ^[number], you have to keep all params to be ^[number].")
            if not _is_tilde_relative_coord(y):     raise ValueError(f"relative param must be ~[number] or ^[number].")
        
        if isinstance(z, str):
            if _is_caret_relative_coord(z):     raise ValueError(f"if you choose to use ^[number], you have to keep all params to be ^[number].")
            if not _is_tilde_relative_coord(z):     raise ValueError(f"relative param must be ~[number] or ^[number].")
        
        self.x, self.y, self.z = x, y, z
    
    def __repr__(self) -> str:
        return f"Position<{self.x}, {self.y}, {self.z}>"

            
                    
            
        