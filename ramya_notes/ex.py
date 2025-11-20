# print(r"hello Mou\nika, wha\ts up ?")     ## hello Mou\nika, wha\ts up ?

##############################################################################


# class BankAccount:
#
#     __balance = 'Rs.10000000'
#
#     @property
#     def show_balance(self):
#         return (f"Your current balance is {self.__balance}")
#
#
# b = BankAccount()
# print(b.show_balance)
#
#
##############################################################################

# name = 'Sita'       ## global variable
#
# def my_name():
#     name = 'Lakshmana'   ## local variable
#
#
# class Sample:
#
#     name = 'Ram'        ## class variable
#
#     def display(self):  ## methods/attributes
#         print(f"My name is {self.name}")
#
#
# print(Sample.name)
#
# s = Sample()
# Sample.display(s)

##############################################################################


def sample():
    yield 10
    yield 'hai'
    yield ['python', 'selenium']
    yield 3.141
    yield (1, 2, 3, 4)

res = sample()
# print(res)

## typecasting
# print(list(res))
# print(tuple(res))


# ## traverse
# for ele in res:
#     print(ele)

## using next()
print(next(res))
print(next(res))
print(next(res))
print(next(res))
print(next(res))
print(next(res))

























