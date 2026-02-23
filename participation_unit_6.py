"""
Textbook: Page 111, Section 6-8
"""

Sophie: dict ={
    'Name' : 'Sophie',
    'Owner' : 'Nia',
    'Animal Type' : 'Cat',
}

Belle: dict ={
    'Name' : 'Belle',
    'Owner' : 'Alexis',
    'Animal Type' : 'Dog',
}

Cookie: dict ={
    'Name' : 'Cookie',
    'Owner' : 'Shanece',
    'Animal Type' : 'Dog',
}

Henry: dict ={
    'Name' : 'Henry',
    'Owner' : 'Julie',
    'Animal Type' : 'Dog',
}

pets_list: list = [Sophie, Belle, Cookie, Henry]



for pets in pets_list:
    print(f'{pets}\n')