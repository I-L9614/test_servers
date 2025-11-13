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




