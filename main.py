import requests

# This function will pass your text to the machine learning model
# and return the top result with the highest confidence
def classify(text):
    key = "0e0b9790-a425-11ee-80a1-c5fd4f387c303038eab4-ecc1-4dd7-9841-83b0ca883524"
    url = "https://machinelearningforkids.co.uk/api/scratch/"+ key + "/classify"

    response = requests.get(url, params={ "data" : text })

    if response.ok:
        responseData = response.json()
        topMatch = responseData[0]
        return topMatch
    else:
        response.raise_for_status()

def answer_question(question):
  #answer = classify(question)
  #category = answer["class_name"]
  category = "food"
  if question in ["what do owls eat?", "what do owls like to eat?", "what do owls like to eat?"]:
    category = "food"
  if question in ["where do owls live?", "where do owls live?", "Where do owls live?"]:
    category = "location"
  if question in ["How many species of owls are there?", "How many species of owls are there?", "How many species of owls are there?"]:
    category = "species"
    
  if category == "food":
    print("🤖 Owls eat a variety of small animals, including mice, rats, frogs, birds")
  elif category == "location":
    print("🤖 Owls live in a variety of habitats, such as forests, mountains, deserts")
  elif category == "species":
    print("🤖 There are about 250 species of owls in the world.")
  elif category == "lifespan":
    print("🤖 Owls live an average of 5-12 years in the wild, longer in captivity.")
  elif category == "size":
    print("🤖 Lengths of about 5–28 inches and wingspans between 1–6.6 feet.")

while True:
  question = input("\n🤖 What would you like to know about owls? \n😃: ")
  answer_question(question)

