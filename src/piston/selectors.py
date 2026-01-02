# src/piston/selectors.py
from typing import Dict, Optional, Union, overload, Tuple, List
from numbers import Real
import re


from piston.entity_types import VALID_ENTITY_TYPES_NAME
from piston.position import Position

class Selector(object):
    def __init__(self, selector_type: str) -> None:
        '''
        A class to implement selector in MCBE command. It aims to select entity in Minecraft World.
        
        :param selector_type: 'p', 'a', 's', 'e', 'r'
        :type selector_type: str
        '''
        if not isinstance(selector_type, str):  raise TypeError(f"selector_type must be a str, but got {type(selector_type).__name__}.")
        self.type = selector_type
        self.params: Dict[str, Union[str, Real]] = {}
    
    def distance(self, min_dist: Real, max_dist: Optional[Real]=None) -> 'Selector':
        '''
        Param of distance
        
        :param min_dist: min distance.
        :type min_dist: Real
        :param max_dist: max distance, if it is None, means infinity.
        :type max_dist: Optional[Real]
        :return: stream input, return it self.
        :rtype: Selector
        '''
        if not isinstance(min_dist, Real):  raise TypeError(f"min_dist must be a number, but got {type(min_dist).__name__}.")
        if min_dist < 0:    raise ValueError(f"min_dist must greater than or equal to zero, but got {min_dist}.")
        if min_dist != 0:   self.params['rm'] = min_dist
        
        if max_dist is not None:
            if not isinstance(max_dist, Real):  raise TypeError(f"max_dist must be a number, but got {type(max_dist).__name__}.")
            self.params['r'] = max_dist
        
        return self
    
    def etype(self, type_name: str) -> 'Selector':
        '''
        etype means "entity type", the type param of selector.
        
        :param type_name: the name of type.
        :type type_name: str
        :return: stream input, return itself.
        :rtype: Selector
        '''
        if not isinstance(type_name, str):  raise TypeError(f"type_name must be a str, but got {type(type_name).__name__}")
        if type_name not in VALID_ENTITY_TYPES_NAME:    raise ValueError(f"type_name must be valid, but got {type_name}. Please check Minecraft Wiki.")
        self.params["type"] = type_name
        
        return self

    @overload
    def position(self, x: Union[None, int, float], y: Union[None, int, float], z: Union[None, int, float]) -> 'Selector': ...
    @overload
    def position(self, x: Position) -> 'Selector': ...
    
    def position(self, x: Union[None, int, float, Position] =None,
                 y: Union[None, int, float]=None,
                 z: Union[None, int, float]=None) -> 'Selector':
        '''
        Set position parameters for the selector using coordinates.

        :param x: X coordinate (optional) or Position, if it is None, it will be ~
        :param y: Y coordinate (optional), if it is None, it will be ~
        :param z: Z coordinate (optional), if it is None, it will be ~
        :return: self
        '''
        if isinstance(x, Position):
            position = x
            self.params['x'] = position.x
            self.params['y'] = position.y
            self.params['z'] = position.z
            return self
        
        if x is None and y is None and z is None:
            return self

        if x is not None:
            if not isinstance(x, Real):
                raise TypeError(f"x must be a number, but got {type(x).__name__}.")
            self.params['x'] = x
        else:
            self.params['x'] = '~'

        if y is not None:
            if not isinstance(y, Real):
                raise TypeError(f"y must be a number, but got {type(y).__name__}.")
            self.params['y'] = y
        else:
            self.params['y'] = '~'

        if z is not None:
            if not isinstance(z, Real):
                raise TypeError(f"z must be a number, but got {type(z).__name__}.")
            self.params['z'] = z
        else:
            self.params['z'] = '~'

        return self
    
    def cuboid(self, dx: Union[None, int, float],
               dy: Union[None, int, float],
               dz: Union[None, int, float]) -> 'Selector':
        
        if dx is not None:
            if not isinstance(dx, Real):
                raise TypeError(f"dx must be a number, but got {type(dx).__name__}.")
            self.params['dx'] = dx
            
        if dy is not None:
            if not isinstance(dy, Real):
                raise TypeError(f"dx must be a number, but got {type(dy).__name__}.")
            self.params['dy'] = dy
            
        if dz is not None:
            if not isinstance(dz, Real):
                raise TypeError(f"dx must be a number, but got {type(dz).__name__}.")
            self.params['dz'] = dz
            
        return self
    
    def scores(self, scores: Dict[str, Union[Tuple[int], List[int]]]) -> 'Selector':
        if not isinstance(scores, dict):
            raise TypeError(f"scores must be a dict, but got {type(scores).__name__}.")
        
        parts: List[str] = []
        for key, val in scores.items():
            if not isinstance(key, str):
                raise TypeError(f"score name must be a str, but got {type(key).__name__}.")

            if isinstance(val, int):
                formatted = str(val)
            elif isinstance(val, (tuple, list)):
                if len(val) != 2:
                    raise ValueError(f"score range for '{key}' must be a 2-tuple (min, max).")
                a, b = val
                if a is None and b is None:
                    raise ValueError(f"score range for '{key}' cannot be (None, None).")
                if a is not None and not isinstance(a, int):
                    raise TypeError(f"range start for '{key}' must be int or None.")
                if b is not None and not isinstance(b, int):
                    raise TypeError(f"range end for '{key}' must be int or None.")
                if a is None:
                    formatted = f"..{b}"
                elif b is None:
                    formatted = f"{a}.."
                else:
                    formatted = f"{a}..{b}"
                    
            elif isinstance(val, str):
                if not re.search(r'\d', val):
                    raise ValueError(f"score string for '{key}' must contain a digit: got '{val}'.")
                formatted = val
            else:
                raise TypeError(f"unsupported score value type for '{key}': {type(val).__name__}")

            parts.append(f"{key}={formatted}")

        self.params['scores'] = "{" + ",".join(parts) + "}"
        return self

