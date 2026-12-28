from abc import ABC,abstractmethod
class Generator(ABC):
 @abstractmethod
 def generate(self,spec:dict)->dict:...
