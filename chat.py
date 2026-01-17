import json
from random import random

import Features
from Brain.AIBrain import ReplyBrain
from Brain.Qna import QuestionsAnswer

from Features.Fun1 import greetMe, takeCommand
from Features.Fun1 import speak
from main import check_catagorie
import torch
import speech_recognition as sr

from train.model import NeuralNet
from train.nltk_utils import bag_of_words, tokenize

user_requests = []


def main_exe():
    device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

    with open('train/JSON/intents.json', 'r') as json_data:
        intents = json.load(json_data)
    # C:\Users\91968\Documents\CREO_1.2\Data\Api.txt
    FILE = "Models/data.pth"
    data = torch.load(FILE)

    input_size = data["input_size"]
    hidden_size = data["hidden_size"]
    output_size = data["output_size"]
    all_words = data['all_words']
    tags = data['tags']
    model_state = data["model_state"]

    model = NeuralNet(input_size, hidden_size, output_size).to(device)
    model.load_state_dict(model_state)
    model.eval()

    # &&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&
    # &&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&
    def chat_creo(file, torch_file, sentence=''):
        with open("train/JSON/" + file + ".json", 'r') as json_data:
            intents = json.load(json_data)

        FILE = "Models/" + torch_file + ".pth"
        data = torch.load(FILE)

        input_size = data["input_size"]
        hidden_size = data["hidden_size"]
        output_size = data["output_size"]
        all_words = data['all_words']
        tags = data['tags']
        model_state = data["model_state"]

        model = NeuralNet(input_size, hidden_size, output_size).to(device)
        model.load_state_dict(model_state)
        model.eval()

        bot_name = "Creo"
        # print("Let's chat! (type 'quit' to exit)")
        while True:
            # sentence = "do you use credit cards?"
            sen = ''
            print("inside " + file + "&&&&&&&&")
            if sentence == '':
                return
            if sentence == "quit":
                break

            sentence = tokenize(sentence)
            X = bag_of_words(sentence, all_words)
            X = X.reshape(1, X.shape[0])
            X = torch.from_numpy(X).to(device)

            output = model(X)
            _, predicted = torch.max(output, dim=1)

            tag = tags[predicted.item()]

            probs = torch.softmax(output, dim=1)
            prob = probs[0][predicted.item()]
            if prob.item() > 0.85:
                for intent in intents['intents']:
                    if tag == intent["tag"]:
                        check_catagorie(intent['responses'][0], sentence)
                        print(f"{bot_name}: {intent['responses'][0]}" + " @ spotify returnning responce")
            else:
                return sen
            return sen

    # &&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&
    ai_name = "creo"

    Features.Fun1.speak("online")
    # Features.Fun1.greetMe()
    sen = ''
    while True:

        print("inside main")
        if not user_requests:
            user_requests.extend(takeCommand().lower().strip(" ").split(' and'))
            sentence = user_requests[0]
            x = user_requests[0]

        else:
            sentence = user_requests[0]

            x = sentence

        # user_requests.append(sentence.split('and'))
        print('***^^^*** user requests : ', user_requests)
        if not user_requests:
            continue

        if sentence == "quit":
            break
        user_requests.pop(0)

        # if 'what' in sentence or 'where' in sentence or 'which' in sentence or 'who' in sentence:
        #     if 'time' in sentence or 'date' in sentence:
        #         pass
        #     else :
        #         print('QNA Requested')
        #         speak(QuestionsAnswer(sentence))
        #         continue

        sentence = tokenize(sentence)
        X = bag_of_words(sentence, all_words)
        X = X.reshape(1, X.shape[0])
        X = torch.from_numpy(X).to(device)

        output = model(X)
        _, predicted = torch.max(output, dim=1)

        tag = tags[predicted.item()]

        probs = torch.softmax(output, dim=1)
        prob = probs[0][predicted.item()]
        if prob.item() > 0.95:  # 0.75
            if tag in 'SPOTIFY':
                sen = chat_creo('spotify', 'spotify', x)
                continue
            if tag in 'whatsapp':
                sen = chat_creo('whatsapp', 'whatsapp', x)
                continue

            for intent in intents['intents']:
                if tag == intent["tag"]:
                    if intent['responses'][0] in "SLEEP":
                        main_run()
                    check_catagorie(intent['responses'][0], sentence)
                    print(f"{ai_name}: {intent['responses']}" + " @ main returnning responce")



        else:
            # print(f"{ai_name}: I do not understand...")
            ans = ReplyBrain(x)
            y = ans.split("\n")
            for z in y:
                speak(z)
            # speak(ans)
            # print("AI Requested !")


def main_run():
    Features.Fun1.speak("going to sleep")
    while True:
        user_input = takeCommand()
        if "wake up" in user_input:
            main_exe()
