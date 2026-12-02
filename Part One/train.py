#imports


#dataset
with open('Part One/input.txt', 'r', encoding='utf-8') as tinyShakespeare:
    text = tinyShakespeare.read()


#print('total characters in the dataset: ', len(text))
#print(text[:1000])

characters = sorted(list(set(text)))
vocab_size = len(characters)

#print(''.join(characters))
#print(vocab_size)

#This code at first appeared quite complicated, but it turns out to be quite simple.

#stoi or String TO Integer, takes the character and current position in the array and links
# them together in a dictionary.

#itos or Integer TO String, takes the current position of the array and the character and links
# them together in a dictionary.

stoi = {ch:i for i, ch in enumerate(characters)}
itos = {i:ch for i, ch in enumerate(characters)}

# so now we are storing {0: 'a', 1: 'b', 2: 'c' ... and also {'a': 0, 'b': 1, 'c': 2 ...

encode = lambda s: [stoi[c] for c in s] #encoder: take a string, output a list of integers
decode = lambda l: ''.join([itos[i] for i in l]) #decoder: take a list of integers, output a string

