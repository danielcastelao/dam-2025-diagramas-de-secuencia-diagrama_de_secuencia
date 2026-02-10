from second import Second

class main:
    print('Main : iniciando interaccion')
    second = Second()
    respuesta = second.mensaje()
    print('Main : valor retornado', respuesta)


if __name__ == '__main__':
    main()