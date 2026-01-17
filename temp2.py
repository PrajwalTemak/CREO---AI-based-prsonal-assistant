from pyfirmata import Arduino


# from Features.Fun1 import takeCommand
pin_13 = 0
try:
    board = Arduino('COM6')
    print(';********')
    pin_12 = board.get_pin('d:8:o')
    pin_13 = board.get_pin('d:9:o')
    pin_7 = board.get_pin('d:7:o')
    print(';********')
    # pin_12.write(1)
except Exception as e:
    print("ardiuno bluthooth should be on for 10 seconds \n before using it",e)


def light_on():
    try:
        print('**LIGHT ON**')
        pin_7.write(0)
    except:
        pass


def light_off():
    try:
        print('**LIGHT OFF**')
        pin_7.write(1)
    except:
        # speak(
        #     'I think you have forget to turn on the arduino, and if it is on wait for a movement let me connect to it')
        pass


def switch_on():
    try:
        print('**SWITCH ON**')
        pin_13.write(0)
    except:
        # speak('I am trying to connect to the arduino')
        pass


def switch_off():
    try:
        print('**SWITCH OFF**')
        pin_13.write(1)
    except:
        pass
        # speak('Please give me some time to connect and restart me ')


