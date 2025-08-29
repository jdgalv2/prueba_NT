import sys
from numeros import primeros_numeros

def main(args):

    numeros = primeros_numeros()
    if args.isnumeric():

        numeros.extract(int(args))
        numeros.calcular_numero_extraido()
    else:
        print("Entrada invalida")

if __name__ == "__main__":
    command_line_args = sys.argv[1]
    main(command_line_args)