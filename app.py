#「app.py」にコードを記述してください。
#画面に入力フォームを1つ用意し、入力フォームから送信したテキストをLangChainを使ってLLMにプロンプトとして渡し、回答結果が画面上に表示されるようにしてください。なお、当コースのLesson8を参考にLangChainのコードを記述してください。
#ラジオボタンでLLMに振る舞わせる専門家の種類を選択できるようにし、Aを選択した場合はAの領域の専門家として、またBを選択した場合はBの領域の専門家としてLLMに振る舞わせるよう、選択値に応じてLLMに渡すプロンプトのシステムメッセージを変えてください。また用意する専門家の種類はご自身で考えてください。
#「入力テキスト」と「ラジオボタンでの選択値」を引数として受け取り、LLMからの回答を戻り値として返す関数を定義し、利用してください。
#Webアプリの概要や操作方法をユーザーに明示するためのテキストを表示してください。
#Streamlit Community Cloudにデプロイする際、Pythonのバージョンは「3.11」としてください。


# 仮想環境において、以下のlangchainやopenai等の必要なライブラリをインストールしておく
# !pip install langchain==0.3.26 openai==1.91.0 langchain-community==0.3.26 langchain-openai==0.3.27 httpx==0.28.1

from dotenv import load_dotenv
load_dotenv()
# Load environment variables from .env file

import streamlit as st

st.title("Chapter6：【提出課題】LLM機能を搭載したWebアプリを開発しよう")
st.write("##### 保守系、革新系の両陣営の政治批評家から政治に関する意見を聞く")
st.write("入力フォームにテキストを入力し、「実行」ボタンを押すことで、入力内容を質問します。")

selected_item = st.radio(
    "保守系の政治批評家に聞くか、革新系の政治批評家に聞くか、動作モードを選択してください。",
    ["保守系の政治批評家", "革新系の政治批評家"]
)

st.divider()

# LangChainによるプロンプトづくり
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage

llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.5) # OpenAIのGPT-4o-miniモデルを利用

input_message = st.text_input(label="質問内容を入力してください。")

if st.button("実行"):
    st.divider()
    if selected_item == "保守系の政治評論家":
        messages = [
            SystemMessage(content="あなたは保守系の政治評論家として振る舞います。"),
            HumanMessage(content=input_message),
        ]
    else:
        messages = [
            SystemMessage(content="あなたは革新系の政治評論家として振る舞います。"),
            HumanMessage(content=input_message),
        ]
    result= llm(messages)
    st.write("### 結果")
    st.write(result.content)