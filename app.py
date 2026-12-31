"""メンバー紹介サイト。members フォルダの user00.py〜user15.py を読んで、カードを並べる"""
import re
import runpy
from pathlib import Path

from flask import Flask, abort, render_template

app = Flask(__name__)
MEMBERS = Path(__file__).parent / "members"
TEXTS = ("name", "tagline", "bio")


def load_member(path):
    """1人分のファイルを読む。書き方の間違いがあっても、ほかの人のカードは出す"""
    user = path.stem
    try:
        data = runpy.run_path(str(path))["member"]
        texts = {key: data[key] for key in TEXTS}
        skills = data["skills"]
        if not all(isinstance(text, str) for text in texts.values()):
            raise TypeError
        if not isinstance(skills, list) or not all(isinstance(skill, str) for skill in skills):
            raise TypeError
    except SyntaxError as error:
        return {"user": user, "error": f"{error.lineno}行目の近くに、書き方の間違いがあります"}
    except Exception:
        return {"user": user, "error": "「\" \"」「,」「[ ]」が消えていないかを見てください"}
    done = all(text.strip() for text in texts.values())
    return {"user": user, **texts, "skills": skills, "done": done}


@app.route("/")
def index():
    members = [load_member(path) for path in sorted(MEMBERS.glob("user*.py"))]
    done = sum(1 for member in members if member.get("done"))
    return render_template("index.html", members=members, done=done)


@app.route("/members/<user>")
def member_page(user):
    path = MEMBERS / f"{user}.py"
    if not re.fullmatch(r"user[0-9]{2}", user) or not path.exists():
        abort(404)
    return render_template("member.html", member=load_member(path))


if __name__ == "__main__":
    app.run(port=5000)
