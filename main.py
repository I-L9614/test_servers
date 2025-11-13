from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import json
import os
from datetime import datetime
import uvicorn




app = FastAPI()

@app.get('/')
def get_test():
    """
    test and point
    """
    return {"msg":"hi from test"}

@app.get('/test/{name}')
def get_name(name:str):
    file_path = 'names.text'
    with open(file_path,'a') as file:
        file.write(f'{name},')
        
    return {f"msg":"saved user"}

apb = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
@app.post('/caesar')
def get_and_encrypt(text:str):
    encrypt = '' 
    for i in text:
        if i == 'w' or i =='W':
            encrypt += apb[0]
        elif i == 'z' or i == 'Z':
            encrypt += apb[1]
        else:
            x = apb.index(i.lower())
            x += 2
            x = x % len(apb)
            encrypt += apb[x]
    return {"encrypt_text":f"{encrypt}"}

@app.get('/fence/encrypt')
def get_and_fence(encrypt:str):
    eq = ''
    neq = ''
    for i,l in enumerate(encrypt):
        if i % 2 == 0:
            eq += i
        else:
            neq += i
    fence = (eq + neq)
    return {"encrypt_text":f"{fence}"}

@app.post('/fence/decrypt')
def return_msg(massage:dict):
    decrypt = ''
    
    return {"decrypt":f"{decrypt}"}



