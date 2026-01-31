from openai import OpenAI
from secret_key import openai_key
client = OpenAI(api_key=openai_key)

client.api_key=openai_key

def poem_on_samosa():
    prompt='write a poem on samosa, only 4 lines please.'

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": prompt},
        ]
    )
    # print(response.choices[0]['message']['content'])
    print(response.choices[0].message.content)
    # print(response['choices'][0]['message']['content'])

if __name__ == '__main__':
    poem_on_samosa()