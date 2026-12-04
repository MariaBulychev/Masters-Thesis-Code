import os
import json
import openai

import data_utils

dataset = "cifar10"
prompt_type = "around"


# Folder for the GPT concept files (set GPT_CONCEPTS_DIR to change it)
GPT_DIR = os.environ.get("GPT_CONCEPTS_DIR", "GPT_concepts")

# The API key is read from the environment so that it never ends up in the code or in logs
if "OPENAI_API_KEY" not in os.environ:
    raise SystemExit("Please set the OPENAI_API_KEY environment variable.")
openai.api_key = os.environ["OPENAI_API_KEY"]

# text-davinci-002 was used for the thesis but OpenAI has since retired it;
# set OPENAI_MODEL to a completions model that is currently available.
MODEL = os.environ.get("OPENAI_MODEL", "text-davinci-002")

prompts = {
    "important" : "List the most important features for recognizing something as a \"goldfish\":\n\n-bright orange color\n-a small, round body\n-a long, flowing tail\n-a small mouth\n-orange fins\n\nList the most important features for recognizing something as a \"beerglass\":\n\n-a tall, cylindrical shape\n-clear or translucent color\n-opening at the top\n-a sturdy base\n-a handle\n\nList the most important features for recognizing something as a \"{}\":",
    "superclass" : "Give superclasses for the word \"tench\":\n\n-fish\n-vertebrate\n-animal\n\nGive superclasses for the word \"beer glass\":\n\n-glass\n-container\n-object\n\nGive superclasses for the word \"{}\":",
    "around" : "List the things most commonly seen around a \"tench\":\n\n- a pond\n-fish\n-a net\n-a rod\n-a reel\n-a hook\n-bait\n\nList the things most commonly seen around a \"beer glass\":\n\n- beer\n-a bar\n-a coaster\n-a napkin\n-a straw\n-a lime\n-a person\n\nList the things most commonly seen around a \"{}\":"
}

base_prompt = prompts[prompt_type]


cls_file = data_utils.LABEL_FILES[dataset]
with open(cls_file, "r") as f:
    classes = f.read().split("\n")


feature_dict = {}

for i, label in enumerate(classes):
    feature_dict[label] = set()
    print("\n", i, label)
    for _ in range(2):
        response = openai.completions.create(
              model=MODEL,
              prompt=base_prompt.format(label),
              temperature=0.7,
              max_tokens=256,
              top_p=1,
              frequency_penalty=0,
              presence_penalty=0
            )
        #clean up responses
        features = response.choices[0].text
        features = features.split("\n-")
        features = [feat.replace("\n", "") for feat in features]
        features = [feat.strip() for feat in features]
        features = [feat for feat in features if len(feat)>0]
        features = set(features)
        feature_dict[label].update(features)
    feature_dict[label] = sorted(list(feature_dict[label]))


json_object = json.dumps(feature_dict, indent=4)
os.makedirs(os.path.join(GPT_DIR, "gpt3_init"), exist_ok=True)
with open(os.path.join(GPT_DIR, "gpt3_init", "gpt3_{}_{}.json".format(dataset, prompt_type)), "w") as outfile:
    outfile.write(json_object)
