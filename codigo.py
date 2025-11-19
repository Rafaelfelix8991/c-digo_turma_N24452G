dividendo = input(' digite o dividendo: ')
divisor = input('digite o divisor: ')

try:
  print(int(dividendo)/int(divisor))
except ZeroDivisionError as erro_z:
  print(erro_z)
  print('nao é possivel fazer divisao por 0')

except ValueError:
  print(float(dividendo)/ float(divisor))

except Exception as erro_generico:
  print(f'erro: {erro_generico}')
