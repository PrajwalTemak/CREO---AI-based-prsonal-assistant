import sys
from asyncio import sleep
# import threading
import Features.Spotify
import Features.Fun1
import Features.whats
from Features.Sample import set_alarm, set_timer
from Features.ardiuno import light_on, light_off, switch_off, switch_on
from Features.calender.calender import insert, fetch
from Features.gesture import start_gesture_detection
from Features.mail import unread_messages, email_msg
import os


def ges():
    start_gesture_detection()


# t1 = threading.Thread(target=ges)


def check_catagorie(res, sentence):
    print(res + "from main.py#################")
    if "EXIT" in res:
        exit_prog()
    elif "GES_DETECT" in res:
        start_gesture_detection()
        # t1.start()
    elif "SET_EVENT" in res:
        insert()
    elif "SET_TIMER" in res:
        set_timer()
    elif "SET_ALARM" in res:
        set_alarm()
    elif "GET_EVENT" in res:
        fetch()
    elif "EMAIL_SEND" in res:
        email_msg(sentence)
    elif "EMAIL_READ" in res:
        unread_messages()
    elif "SCREENSHOT" in res:
        Features.Fun1.screenshot()
    elif res in "LIGHT_ON":
        light_on()
    elif res in "LIGHT_OFF":
        light_off()
    elif res in "SWITCH_ON":
        switch_on()
    elif res in "SWITCH_OFF":
        switch_off()
    elif res in "ALL_ON":
        light_on()
        switch_on()
    elif res in "ALL_OFF":
        light_off()
        switch_off()
    elif res in "SEND_MESSAGE":
        Features.whats.msg(sentence)
    elif res in "VOICE_CALL_TO":
        Features.whats.whatscall(sentence)
    elif res in "VIDEO_CALL_TO":
        Features.whats.whatsvideocall(sentence)
    elif res in "SHOW_PROFILE":
        Features.whats.whatsprofileOther(sentence)
    elif res in "CODE":
        Features.Fun1.code(sentence)
    elif res in "OPEN_APP":
        Features.Fun1.open_app(sentence)
    elif res in "BY":
        Features.Fun1.good_bye()
    elif res in "SET_VOLUME":
        Features.Spotify.set_vol(sentence)
    elif res in "OPEN_SPOTIFY":
        # print("Opening spotify !")
        Features.Spotify.open_spotify()

    elif res in "SPOTIFY_NEXT_SONG":
        # print("Playing next song !")
        Features.Spotify.next_song()

    # elif res in "SPOTIFY_FAV_PLAYLIST":
    # print("Playing your favourite playlist !")

    elif res in "PAUSE_SPOTIFY_SONG":
        # print("Pausing the music !")
        Features.Spotify.pause_song()

    elif res in "CLOSE_SPOTIFY":
        # print("Closing the spotify !")
        Features.Spotify.close_spotify()
    elif res in "SPECIFIC_SONG":
        # print("PLaying specific song !")
        Features.Spotify.play_specific_song(sentence)
    elif res in "TIME":
        Features.Fun1.ttime()
    elif res in "DATE":
        Features.Fun1.date()

    # else:
    # speak(ReplyBrain(sentence))


# functions------------------------------------------------------------

def exit_prog():
    sys.exit()
