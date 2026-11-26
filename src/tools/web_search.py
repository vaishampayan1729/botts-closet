"""
functions related to web search by various agents
"""

import ollama
from dotenv import load_dotenv

load_dotenv()

#===============================================================================#
#                                     Web Search                                # 
#===============================================================================#

def search_web(query: str):
    return ollama.web_search(query)
