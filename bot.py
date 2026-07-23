import random

ramdomness = 7
test = False

I_T = {}
T_I = {}
ID = 0

gram = [
    ".", "?", "!", ":", ";", ",", "(", ")", "[", "]", "{", "}", "'", '"', "_",
    "/", "|", "`", "~", "@", "#", "$", "%", "^", "&", "*", "+", "=", "<", ">",
    "0", "1", "2", "3", "4", "5", "6", "7", "8", "9"
]
contractions = {
    "i'm": "i am",
    "you're": "you are",
    "he's": "he is",
    "she's": "she is",
    "it's": "it is",
    "we're": "we are",
    "they're": "they are",
    "that's": "that is",
    "what's": "what is",
    "where's": "where is",
    "who's": "who is",
    "how's": "how is",
    "let's": "let us",
    "there's": "there is",
    "here's": "here is",
    "i've": "i have",
    "you've": "you have",
    "we've": "we have",
    "they've": "they have",
    "i'll": "i will",
    "you'll": "you will",
    "he'll": "he will",
    "she'll": "she will",
    "we'll": "we will",
    "they'll": "they will",
    "i'd": "i would",
    "you'd": "you would",
    "he'd": "he would",
    "she'd": "she would",
    "we'd": "we would",
    "they'd": "they would",
    "can't": "cannot",
    "won't": "will not",
    "don't": "do not",
    "doesn't": "does not",
    "didn't": "did not",
    "isn't": "is not",
    "aren't": "are not",
    "wasn't": "was not",
    "weren't": "were not",
    "hasn't": "has not",
    "haven't": "have not",
    "hadn't": "had not",
    "wouldn't": "would not",
    "couldn't": "could not",
    "shouldn't": "should not",
    "mustn't": "must not",
    "mightn't": "might not",
    "needn't": "need not",
    "ain't": "is not",  # informal
    "ma'am": "madam",
    "o'clock": "of the clock",
    "y'all": "you all"
}

fixs = {
    "-": " ",
    "’": "'",
    "—": " ",
}


def word_as_id(word):
  global ID

  if word == "":
    return -1

  if word not in T_I:
    T_I[word] = ID
    I_T[ID] = word
    ID += 1
  return T_I[word]


type = True

convos = []

count = 0


def sentence_as_id(sentence):
  ids = []
  sentence = sentence.strip().lower()

  for i in fixs:
    sentence = sentence.replace(i, fixs[i])
  for i in contractions:
    sentence = sentence.replace(i, contractions[i])
  for i in gram:
    sentence = sentence.replace(i, " " + i)

  sentence = sentence

  for word in sentence.split():
    id = word_as_id(word)
    if id != -1:
      ids.append(id)
  return ids


with open("data.txt", "r") as f:
  for sen in f:
    if type:
      convos.append([sentence_as_id(sen), [], 0])
    else:
      convos[count][1] = sentence_as_id(sen)
      count += 1
    type = not type


def get_word_chance(word, sen):
  count = 0
  used = 0

  for i in range(len(sen)):
    if i > 0 and sen[i] == word and sen[i - 1] == sen[-1]:
      return 0

  for i in convos:
    responce = i[1]
    likeness = i[2]
    if likeness > 0:
      for j in range(len(responce)):
        if j < len(responce):
          back1 = (j - 1 < 0 and sen[-1] == -1) or responce[j - 1] == sen[-1]
          back2 = (j - 2 < 0 and sen[-2] == -1) or responce[j - 2] == sen[-2]
          if back1 and back2:
            used += likeness
            if responce[j] == word:
              count += likeness

  if count == 0:
    return 0

  return used / count


def print_sen(sen, add, final):
  if final or test:
    text = ""
    if sen == -1:
      print("No response found.")
      return "No response found."
    else:
      for word in sen:
        if word != -1:
          if I_T[word] not in gram and text != "":
            text += " "
          text += I_T[word]
      print(add, text)
      return text


def snake(sen):
  layer = ""
  for word in sen:
    if word != -1:
      layer += "_ "

  print_sen(sen, layer + "Current: ", False)

  best_scores = [0] * ramdomness
  best_words = [-1] * ramdomness

  for id in I_T:
    score = get_word_chance(id, sen)
    if score > best_scores[ramdomness - 1]:
      best_scores[ramdomness - 1] = score
      best_words[ramdomness - 1] = id
      best_scores.sort(reverse=True)
      best_words.sort(key=lambda i: get_word_chance(i, sen), reverse=True)

  while len(best_words) > 0:
    word = best_words[random.randint(0, len(best_words) - 1)]
    if word == -1:
      best_words.remove(word)
    else:
      print_sen([word], layer + "Trying: ", False)
      senP = sen.copy()
      senP.append(word)
      best_words.remove(word)
      if len(senP) > 20:
        print_sen(senP, layer + "Success: ", False)
        return senP
      output = snake(senP)
      if output != -1:
        print_sen(output, layer + "Success: ", False)
        return output
  if len(sen) > 12:
    print_sen(sen, layer + "Success: ", False)
    return sen
  print_sen(sen, layer + "failed:", False)
  return -1

def chatBack(Usen):
  Usen = sentence_as_id(Usen)
  for convo in convos:
    likeness = 0
    for Uword in Usen:
      for Cword in convo[0]:
        if Uword == Cword:
          likeness += 1
    likeness /= len(Usen) * len(convo[0])
    if likeness > 0.03:
      convo[2] = likeness
    else:
      convo[2] = 0
  sen = snake([-1, -1])
  return print_sen(sen, "Bot: ", True)
