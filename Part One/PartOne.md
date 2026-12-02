# Part One

Part One covers the tutorial, following closely to ensure that everything runs correctly. Subsequent parts will involve experimenting and developing on the ideas formed here.
<br>

<li>First the tiny shakespeare dataset was downloaded from: https://github.com/karpathy/char-rnn/blob/master/data/tinyshakespeare/input.txt </li>

<li>Following this, the dataset is read into the python file train.py, where the code for part one will be written. </li>

<li>The input.txt file is saved as an input, and then checked for the number of characters present: </li>
 
  > 1,115,394 

<li>And then by displaying the first 1000 characters:</li>
 
  > 
    First Citizen:
    Before we proceed any further, hear me speak.

    All:
    Speak, speak.

    First Citizen:
    You are all resolved rather to die than to famish?

    All:
    Resolved. resolved.

    First Citizen:
    First, you know Caius Marcius is chief enemy to the people.

    All:
    We know't, we know't.

    First Citizen:
    Let us kill him, and we'll have corn at our own price.
    Is't a verdict?

    All:
    No more talking on't; let it be done: away, away!

    Second Citizen:
    One word, good citizens.

    First Citizen:
    We are accounted poor citizens, the patricians good.
    What authority surfeits on would relieve us: if they
    would yield us but the superfluity, while it were
    wholesome, we might guess they relieved us humanely;
    but they think we are too dear: the leanness that
    afflicts us, the object of our misery, is as an
    inventory to particularise their abundance; our
    sufferance is a gain to them Let us revenge this with
    our pikes, ere we become rakes: for the gods know I
    speak this in hunger for bread, not in thirst for revenge.

<li> This is commented out in the final python program but useful to check that the dataset is present and in a format that can be worked with going forward.

<li> The characters in this dataset are seperated into a set, and then placed into a list and sorted to show all of the characters used in this dataset:

    >  !$&',-.3:;?ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz

<li> This also includes space ' ' and the new line character. This shows that there are 65 characters to account for in the language model.

<li> With the full list of characters accounted for, they need to be converted into something that the computer can perform calculations on, also known as encoding.

<li> For this tutorial project, the code provided in the youtube video was used:

![Annotated Tokeniser code](image.png)

<details>
<summary>//This code at first appeared quite complicated, but it turns out to be quite simple.

//stoi or String TO Integer, takes the character and current position in the array and links
//them together in a dictionary.

//itos or Integer TO String, takes the current position of the array and the character and links
//them together in a dictionary.

stoi = {ch:i for i, ch in enumerate(characters)}
itos = {i:ch for i, ch in enumerate(characters)}

//so now we are storing {0: 'a', 1: 'b', 2: 'c' ... and also {'a': 0, 'b': 1, 'c': 2 ...

encode = lambda s: [stoi[c] for c in s] #encoder: take a string, output a list of integers
decode = lambda l: ''.join([itos[i] for i in l]) #decoder: take a list of integers, output a string</summary>