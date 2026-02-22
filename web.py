import streamlit as st
import functions
import hashlib

def add_todo():
    todo = st.session_state["new_todo"].strip()
    if todo:
        todos = functions.get_todos()
        todos.append(todo + "\n")
        functions.write_todo(todos)
    st.session_state["new_todo"] = ""

st.title("My todos app.")
st.subheader("This is my todos app.")
st.write("This app is to increase your productivity.")

todos = functions.get_todos()

remaining = []
changed = False

for i, todo in enumerate(todos):
    clean = todo.strip()

    # stable-ish key: hash(todo text) + index to avoid collisions for duplicates
    key = "todo_" + hashlib.md5(todo.encode("utf-8")).hexdigest() + f"_{i}"

    checked = st.checkbox(clean, key=key)
    if checked:
        changed = True
        # IMPORTANT: clear this checkbox state so it won't "stick" on rerun
        del st.session_state[key]
    else:
        remaining.append(todo)

if changed:
    functions.write_todo(remaining)
    st.rerun()

st.text_input(
    label="",
    placeholder="Add new todo...",
    on_change=add_todo,
    key="new_todo"
)