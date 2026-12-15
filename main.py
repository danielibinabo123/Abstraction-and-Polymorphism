from abc import ABC,abstractmethod
class AbsClass(ABC):
    def Print(self,x):
        print(f"passsed value:{x}")

    @abstractmethod
    def task(self):
        print("We are inside abstract class")

class test_class(AbsClass):
    def task(self):
        print("We are inside a test class task")

test_obj=test_class()
test_obj.task()
test_obj.Print(100)       