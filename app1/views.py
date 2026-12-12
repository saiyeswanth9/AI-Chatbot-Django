import os
from dotenv import load_dotenv
from django.shortcuts import render
from langchain_groq import ChatGroq

load_dotenv()

def user_chat(request):

    if request.method == 'POST':

        q = request.POST.get("question", "").strip()

        if not q:
            return render(request, "home.html", {
                'error': 'Please enter a question.'
            })

        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            return render(request, "home.html", {
                'error': 'API key is missing.'
            })

        try:
            model1 = ChatGroq(
                model="openai/gpt-oss-20b",
                temperature=0,
                api_key=api_key
            )

            ans = model1.invoke(q)

            return render(request, "home.html", {
                'ans': ans.content
            })

        except Exception as e:
            return render(request, "home.html", {
                'error': str(e)
            })

    return render(request, "home.html")