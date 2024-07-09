#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import google.generativeai as genai
import os
import argparse as ap
from dotenv import load_dotenv
import logger

def getArgs():
    """ Terminal Arguments Section """
    parser = ap.ArgumentParser(
        prog='Terminal Gemini'
    )

    parser.add_argument(
        '-q', '--query',
        type=str,
        action='store',
        help='Type Question in "quotes"'
    )

    parser.add_argument(
        '-o', '--output',
        type=str,
        action='store',
        help='Output fileName'
    )

    parser.add_argument(
        '-m', '--model',
        type=str,
        action='store',
        help='''Choose Gemini Model:
                gemini-1.5-flash
                gemini-1.5-pro
                gemini-1.5.ultra'''
    )

    args = parser.parse_args()

    """ Conditionals for Args """
    if args.query == None:
        query = input("Enter query: ")
        question = "Question: "+query

    else:
        query = args.query
        question = "Question: "+query

    if args.output == None:
        outfile = str(input("\nOutfile = ")+".log")

    else:
        outfile = f"{args.output}.log"

    if args.model == None:
        model="gemini-1.5-flash"
        #model="gemini-1.5-pro"
        #model="gemini-1.5-ultra"

    else:
        model = f"{args.model}"
    return question, outfile, model

#def apiKey():
    #load_dotenv()
    #GAPI_KEY = os.getenv('GOOGLE_API_KEY')
    #genai.configure(api_key=GAPI_KEY)

def response(question, model):
    load_dotenv()
    #api_key = apiKey()
    GAPI_KEY = os.getenv('GOOGLE_API_KEY')
    genai.configure(api_key=GAPI_KEY)
    model = genai.GenerativeModel(model)
    response = model.generate_content(question)
    return response

def answer(resp, model):
    print(f"{model}: {resp.text}")
    print(f"{resp.prompt_feedback}")

def main():
    question, outfile, model = getArgs()
    resp = response(question, model)
    logger.LogAnswers(question, outfile, model, resp)
    answer(resp, model)

if __name__ == "__main__":
    main()
