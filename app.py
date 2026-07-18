import streamlit as st
#create task list
if "tasks" not in st.session_state:
    st.session_state.tasks = []
#title
st.title("📝 TO-DO LIST")
#Enter task
task = st.text_input("Enter a new task")
#add button
if st.button("Add Task"):
    if task != "":
        st.session_state.tasks.append(task)
        st.success("Task added successfully!")
    else:
        st.warning("please enter a task.")
st.subheader("Your Tasks")
if len(st.session_state.tasks) == 0:
    st.write("No tasks available.")
else:
    for i in range(len(st.session_state.tasks)):
        st.write(f"{i+1}.{st.session_state.tasks[i]}")
st.subheader("Delete Task")
task_number = st.number_input("Enter task number to delete",
   min_value = 1,
   step = 1   
)
if st.button("Delete Task"):
    if 1 <= task_number <= len(st.session_state.tasks):
        st.session_state.tasks.pop(int(task_number)-1)   
        st.success("Task deleted successfully!")    
        st.rerun()
    else:
        st.error("Invalid task number!")
    