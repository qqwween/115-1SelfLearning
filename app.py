import os
from dotenv import load_dotenv
from notion_client import Client
from flask import Flask, request

load_dotenv()
notion = Client(auth=os.getenv("NOTION-TOKEN"))

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index() -> str:
    return "Hello World"

@app.route("/send", methods=["GET"])
def sendMessage() -> str:
    title = request.args.get("title")
    date = request.args.get("date")
    amount = request.args.get("amount")
    Type = request.args.get("type")
    note = request.args.get("note")

    response = notion.pages.create(
        parent={
            "data_source_id": os.getenv("DATABASE-ID")
        },
        properties={
            "名稱": {
                "title": [
                    {
                        "text": {
                            "content": title
                        }
                    }
                ]
            },

            "日期": {
                "date": {
                    "start": date
                }
            }, 

            "金額": {
                "number": int(amount)
            }, 

            "類別": {
                "select": {
                    "name": Type
                }
            }, 

            "備註": {
                "rich_text": [
                    {
                        "text": {
                            "content": note
                        }
                    }
                ]
            }
        }
    )
    return "Finished"


if __name__ == "__main__":
    app.run(debug=True)