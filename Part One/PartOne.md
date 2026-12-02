# Part One

Part One covers the tutorial, following closely to ensure that everything runs correctly. Subsequent parts will involve experimenting and developing on the ideas formed here.



* First the tiny shakespeare dataset was downloaded from: https://github.com/karpathy/char-rnn/blob/master/data/tinyshakespeare/input.txt

* Following this, the dataset is read into the python file train.py, where the code for part one will be written.

* The input.txt file is saved as an input, and then checked for the number of characters present:
 
    > 1,115,394 

* And then by displaying the first 1000 characters:

    > First Citizen:
    Before we proceed any further, hear me speak.
    >
    > All:
    Speak, speak.
    >
    > First Citizen:
    You are all resolved rather to die than to famish?
    >
    > All:
    Resolved. resolved.
    >
    > First Citizen:
    First, you know Caius Marcius is chief enemy to the people.
    >
    > All:
    We know't, we know't.
    >
    > First Citizen:
    Let us kill him, and we'll have corn at our own price.
    Is't a verdict?
    >
    > All:
    No more talking on't; let it be done: away, away!
    >
    > Second Citizen:
    One word, good citizens.
    >
    > First Citizen:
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

*  This is commented out in the final python program but useful to check that the dataset is present and in a format that can be worked with going forward.

*  The characters in this dataset are seperated into a set, and then placed into a list and sorted to show all of the characters used in this dataset:

    >  !$&',-.3:;?ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz

*  This also includes space ' ' and the new line character. This shows that there are 65 characters to account for in the language model.

*  With the full list of characters accounted for, they need to be converted into something that the computer can perform calculations on, also known as encoding.

*  Encoding will convert the characters into an integer, and decoding will convert integers back into characters again, so that an output can be read by humans.

*  For this tutorial project, the code provided in the youtube video was used:

![Annotated decoder/encoder code snippet](image.png)

*  After the characters have been paired into the itos and stoi dictionaries, two lambda functions, decode and encode, are used to now convert between the two formats,
   for example:

    > print(encode('hello world))
    >
    > [46, 43, 50, 50, 53, 1, 61, 53, 56, 50, 42]

    > print(decode([46, 43, 50, 50, 53, 1, 61, 53, 56, 50, 42]))
    >
    > hello world
