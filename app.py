import streamlit as st
import pandas as pd
from agent_2 import RPSAgent

#state initalizaiotn
if "history" not in st.session_state:
    st.session_state.history = []

if "scores" not in st.session_state:
    st.session_state.scores = {"Agent": 0, "User": 0, "Draw": 0}

if "agent" not in st.session_state:
    st.session_state.agent = RPSAgent("mistral")

if "results_log" not in st.session_state:
    st.session_state.results_log = []

if "current_model" not in st.session_state:
    st.session_state.current_model = "mistral"


#tital and model switch
st.title("Adaptive RPS Agent")

provider = st.selectbox("Choose Model", ["mistral", "gemini"])

#reset agent if model chnages
if st.session_state.current_model != provider:
    st.session_state.agent = RPSAgent(provider)
    st.session_state.current_model = provider
    st.session_state.history = []
    st.session_state.scores = {"Agent": 0, "User": 0, "Draw": 0}
    st.session_state.results_log = []

# st.write("Try repeating a move and see if the agent adapts")

#game logic
def get_winner(agent, user):
    if agent == user:
        return "Draw"

    rules = {"Rock": "Scissors", "Paper": "Rock", "Scissors": "Paper"} ###
    return "Agent" if rules[agent] == user else "User"


#buttons
col1, col2, col3 = st.columns(3)

user_move = None

if col1.button("🪨 Rock"):
    user_move = "Rock"

if col2.button("📄 Paper"):
    user_move = "Paper"

if col3.button("✂️ Scissors"):
    user_move = "Scissors"


#main exec
if user_move:
    history = st.session_state.history

    #agent decision
    decision = st.session_state.agent.move(history)
    agent_move = decision.move

    #update history
    st.session_state.history.append(user_move)

    #decide winner
    winner = get_winner(agent_move, user_move)
    st.session_state.scores[winner] += 1

    #Log for graph
    st.session_state.results_log.append({
        "Round": len(st.session_state.history),
        "Agent": st.session_state.scores["Agent"],
        "User": st.session_state.scores["User"]
    })

    #results
    st.subheader("Result")

    r1, r2, r3 = st.columns(3)
    r1.metric("You", user_move)
    r2.metric("Agent", agent_move)
    r3.metric("Winner", winner)


#show score and graph
st.divider()

colA, colB = st.columns(2)

# with colA:
st.subheader("📊 Score")
st.write(st.session_state.scores)

# with colB:
#     st.subheader("📈 Performance")
#
#     if st.session_state.results_log:
#         df = pd.DataFrame(st.session_state.results_log)
#         st.line_chart(df.set_index("Round"))


#llm reasoning in bottom
if user_move:
    st.divider()

    with st.expander("See Agent Reasoning"):
        # st.write(f"**Analysis:** {decision.analysis}")
        st.write(f"**Analysis:** {decision.analysis}")
        st.write(f"**Prediction:** {decision.prediction}")


#reset buton-- clears history and scores
st.divider()

if st.button("Reset Game"):
    st.session_state.history = []
    st.session_state.scores = {"Agent": 0, "User": 0, "Draw": 0}
    st.session_state.results_log = []
    st.session_state.agent = RPSAgent(provider)