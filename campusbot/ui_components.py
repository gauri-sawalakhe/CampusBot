"""Streamlit styling and small browser-side UI helpers."""

import json
import re
from html import escape

import streamlit as st


THEMES = {
    "Light": {
        "bg": "#F5F8FE", "sidebar": "#EAF1FC", "card": "#FFFFFF",
        "text": "#172554", "muted": "#64748B", "accent": "#2563EB",
        "border": "#DCE6F5", "user": "#DBEAFE", "assistant": "#FFFFFF",
    },
    "Dark": {
        "bg": "#0B1220", "sidebar": "#111C30", "card": "#18263D",
        "text": "#F1F5F9", "muted": "#A9B9CE", "accent": "#60A5FA",
        "border": "#2B3B54", "user": "#173B64", "assistant": "#18263D",
    },
}


def apply_theme(theme: str) -> None:
    colors = THEMES[theme]
    st.markdown(
        f"""
        <style>
        .stApp {{ background: {colors['bg']}; color: {colors['text']}; }}
        .block-container {{ max-width: 1150px; padding-top: 2rem; }}
        [data-testid="stSidebar"] {{ background: {colors['sidebar']}; }}
        [data-testid="stSidebar"] * {{ color: {colors['text']}; }}
        h1,h2,h3,p,label,.stMarkdown {{ color: {colors['text']}; }}
        [data-testid="stCaptionContainer"] p {{ color: {colors['muted']}; }}
        .stButton > button {{
          min-height: 42px; border-radius: 12px; border: 1px solid {colors['border']};
          background: {colors['card']}; color: {colors['text']}; font-weight: 600;
        }}
        .stButton > button:hover {{ border-color: {colors['accent']}; color: {colors['accent']}; }}
        .stButton > button:focus-visible, button:focus-visible {{
          outline: 3px solid {colors['accent']}; outline-offset: 2px;
        }}
        .stMarkdown, [data-testid="stChatMessage"] {{
          overflow-wrap: anywhere;
        }}
        [data-testid="stChatMessage"] {{
          background: {colors['assistant']}; border: 1px solid {colors['border']};
          border-radius: 16px; padding: 12px;
        }}
        [data-testid="stChatInput"] {{
          background: {colors['card']}; border: 1px solid {colors['border']};
          border-radius: 16px;
        }}
        [data-testid="stChatInput"] textarea {{ color: {colors['text']}; }}
        [data-baseweb="select"] > div {{
          background: {colors['card']}; color: {colors['text']};
          border-color: {colors['border']};
        }}
        [data-testid="stDataFrame"] {{ overflow-x: auto; }}
        hr {{ border-color: {colors['border']}; }}
        @media (max-width: 640px) {{
          .block-container {{ padding: 1rem 0.75rem 2rem; }}
          [data-testid="stChatMessage"] {{ padding: 0.65rem; }}
          .stButton > button {{ min-height: 44px; white-space: normal; }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def copy_button(
    text: str,
    key: str,
    label: str,
    copied_label: str = "Copied",
    failure_label: str = "Could not copy this answer.",
) -> None:
    escaped_text = (
        json.dumps(text)
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
    )
    button_id = "copy-" + re.sub(r"[^a-zA-Z0-9_-]", "-", key)
    st.components.v1.html(
        f"""
        <button id="{button_id}" type="button" aria-label="{escape(label, quote=True)}"
          style="border:1px solid #94a3b8;border-radius:8px;
          padding:5px 10px;background:transparent;cursor:pointer">
          {escape(label)}
        </button>
        <script>
        const answerText = {escaped_text};
        const copyButton = document.getElementById({json.dumps(button_id)});
        copyButton.addEventListener("click", async () => {{
          try {{
            await navigator.clipboard.writeText(answerText);
            copyButton.textContent = {json.dumps(copied_label)};
          }} catch (error) {{
            let copied = false;
            try {{
              const input = document.createElement("textarea");
              input.value = answerText;
              input.setAttribute("readonly", "");
              input.style.position = "fixed";
              input.style.opacity = "0";
              document.body.appendChild(input);
              input.select();
              copied = document.execCommand("copy");
              input.remove();
            }} catch (fallbackError) {{
              copied = false;
            }}
            copyButton.textContent = copied
              ? {json.dumps(copied_label)}
              : {json.dumps(failure_label)};
          }}
        }});
        </script>
        """,
        height=42,
        scrolling=False,
        key=key,
    )
