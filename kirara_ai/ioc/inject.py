from functools import wraps
from inspect import signature
from typing import Any, Callable, Optional, Type

from kirara_ai.ioc.container import DependencyContainer


def get_all_attributes(cls):
    if not hasattr(cls, "__annotations__"):
        return {}
    attributes = dict(cls.__annotations__.items())
    # 获取父类的属性和方法
    for base in cls.__bases__:
        attributes.update(get_all_attributes(base))

    return attributes


class Inject:
    def __init__(self, container: Optional[DependencyContainer] = None):
        self.container = container

    def create(self, target: type):
        # 注入类
        injected_class = self.__call__(target)
        # 注入构造函数
        return self.inject_function(injected_class)

    def __call__(self, target: Any):
        # 如果修饰的是一个类
        if isinstance(target, type):
            return self.inject_class(target)
        # 如果修饰的是一个函数
        elif callable(target):
            return self.inject_function(target)
        else:
            raise TypeError(
                "Inject can only be used on classes, functions."
            )

    def inject_class(self, cls: Type):
        # 遍历类的属性，尝试注入依赖
        for name, injecting_type in get_all_attributes(cls).items():
            attr = getattr(cls, name) if hasattr(cls, name) else None
            setattr(cls, name, self.inject_property(name, cls, injecting_type, attr))
        return cls

    def inject_function(self, func: Callable):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # 获取函数的参数签名
            pass

        return wrapper

    def inject_property(self, name, cls, injecting_type, prop: Optional[property]):
        # 获取 property 的 fget, fset, fdel
        backing_name = f"_{name}_value"
        
        # 定义默认的 getter 方法 (使用实例属性存储值)
        def default_fget(_self):
            return getattr(_self, backing_name, None)

        # 定义默认的 setter 方法 (使用实例属性存储值)
        def default_fset(_self, value):
            pass

        # 定义默认的 deleter 方法 (使用实例属性存储值)
        def default_fdel(_self):
            pass

        # 如果已有属性，使用其方法，否则使用默认方法
        if prop:
            fget = prop.fget or default_fget
            fset = prop.fset or default_fset
            fdel = prop.fdel or default_fdel
        else:
            fget = default_fget
            fset = default_fset
            fdel = default_fdel

        # 为 property 的 fget 注入依赖
        @wraps(fget)
        def new_fget(_self):
            # 获取 property 的返回值
            pass

        # 返回新的 property
        return property(new_fget, fset, fdel)

    def find_container(self, args, kwargs):
        # 检查是否有 DependencyContainer 对象作为参数传递进来
        for arg in args:
            if isinstance(arg, DependencyContainer):
                return arg
        for key, value in kwargs.items():
            if isinstance(value, DependencyContainer):
                return value
        return None
