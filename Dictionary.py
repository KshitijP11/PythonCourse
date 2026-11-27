acronyms = {'IDK': "I don't know", 'Lol': 'Laugh out Loud', 'TBH':'To Be Honest'}
sentence = 'IDK'+" What Happened " + 'TBH'
translation = acronyms.get('IDK') + " What Happenned " + acronyms.get('TBH')
del acronyms['Lol']
print(sentence)
print(translation)
print(acronyms)

