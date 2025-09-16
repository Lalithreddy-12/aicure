
import streamlit as st
import joblib, json, os, datetime
import pandas as pd
import numpy as np
from utils.predict import load_model, predict_with_explanation

st.set_page_config(page_title='AICURE — Smart Symptom Triage & Health Companion', layout='wide')

# --- Simulated DB (kept in session_state) ---
if 'db' not in st.session_state:
    st.session_state.db = {
        'users': [
            {'id':1, 'email':'user@example.com','password':'password123','name':'John Doe',
             'medicalHistory':[], 'menstrualData':[], 'appointments':[], 'mentalHealthAssessments':[]}
        ],
        'doctors':[
            {'id':1,'name':'Dr. Sarah Smith','specialty':'Cardiologist','city':'New York','rating':4.8},
            {'id':2,'name':'Dr. Michael Johnson','specialty':'Neurologist','city':'Boston','rating':4.5},
            {'id':3,'name':'Dr. Emily Chen','specialty':'Psychiatrist','city':'San Francisco','rating':4.9},
        ],
        'mentalHealthQuestions':[
            "I feel tense or 'wound up'",
            'I still enjoy the things I used to enjoy',
            'I get a sort of frightened feeling as if something awful is about to happen',
            'I can laugh and see the funny side of things',
            'Worrying thoughts go through my mind',
            'I feel cheerful',
            'I can sit at ease and feel relaxed',
            'I feel as if I am slowed down',
            "I get a sort of frightened feeling like 'butterflies' in the stomach",
            'I have lost interest in my appearance',
            'I feel restless as if I have to be on the move',
            'I look forward with enjoyment to things',
            'I get sudden feelings of panic',
            'I can enjoy a good book or radio or TV program'
        ]
    }

if 'current_user' not in st.session_state:
    st.session_state.current_user = None

# --- Helpers ---
def save_user(user):
    # replace or append user in session db
    users = st.session_state.db['users']
    for i,u in enumerate(users):
        if u['id'] == user['id']:
            users[i] = user
            break
    else:
        users.append(user)
    st.session_state.db['users'] = users

def login(email, password):
    users = st.session_state.db['users']
    for u in users:
        if u['email'] == email and u['password'] == password:
            st.session_state.current_user = u
            return True
    return False

def signup(name, email, password):
    users = st.session_state.db['users']
    if any(u['email'] == email for u in users):
        return False, 'User exists'
    new_user = {'id': len(users)+1, 'email':email, 'password':password, 'name':name,
                'medicalHistory':[], 'menstrualData':[], 'appointments':[], 'mentalHealthAssessments':[]}
    users.append(new_user)
    st.session_state.db['users'] = users
    st.session_state.current_user = new_user
    return True, ''

# --- Navigation ---
PAGES = ['Home','Services','Analyzer','Chatbot','Mental Health','Menses','Login','Sign Up','Dashboard','About']

st.sidebar.title('AICURE — Navigation')
page = st.sidebar.radio('Go to', PAGES, index=0)

# --- Page Implementations ---
def page_home():
    st.header('Your Personal Health Companion — AICURE')
    st.write('A demo Smart Symptom Triage and Health Companion. Features inspired from provided HTML UI.')
    col1, col2 = st.columns([2,1])
    with col1:
        st.subheader('Why choose AICURE?')
        st.markdown('- Smart Health Analyzer (upload reports)\n- AI Health Assistant (chatbot placeholder)\n- Mental Health Analysis\n- Menstrual Tracker & Appointments')
    with col2:
        st.image('https://images.unsplash.com/photo-1576091160550-2173dba999ef?ixlib=rb-1.2.1&auto=format&fit=crop&w=800&q=60', use_column_width=True)
    st.markdown('---')
    st.subheader('Features')
    cols = st.columns(4)
    cols[0].metric('Health Analyzer','Upload & analyze')
    cols[1].metric('AI Assistant','Symptom chat')
    cols[2].metric('Mental Health','Assessment & history')
    cols[3].metric('Cycle Tracker','Menses & predictions')

def page_services():
    st.header('Services')
    st.write('Medical Document Analysis, AI Health Assistant, Mental Health Analysis, Menstrual Tracking, Appointments, Medication Management.')
    st.info('This app is a demo. Replace synthetic logic with real models and clinical data for production.')

def page_analyzer():
    st.header('Health Document Analyzer')
    st.write('Upload medical reports, scans, or prescriptions for analysis. (Placeholder)')
    uploaded = st.file_uploader('Upload PDFs or images', accept_multiple_files=True, type=['pdf','png','jpg','jpeg'])
    if uploaded:
        st.success(f'Received {len(uploaded)} file(s). (Analysis placeholder)')
        st.button('Run Analysis (placeholder)', on_click=lambda: st.success('Analysis complete — see recommendations (demo).'))

def page_chatbot():
    st.header('AI Health Assistant (Demo)')
    st.write('This is a placeholder for an AI chat assistant. Integrate with an LLM or backend for real responses.')
    if 'messages' not in st.session_state:
        st.session_state.messages = [{'from':'bot','text':"Hello! I'm your health assistant. How can I help today?"}]
    for msg in st.session_state.messages:
        if msg['from']=='bot':
            st.info(msg['text'])
        else:
            st.write('**You:** '+msg['text'])
    msg = st.text_input('Type your message here...')
    if st.button('Send'):
        if msg.strip():
            st.session_state.messages.append({'from':'user','text':msg})
            # echo back as placeholder
            st.session_state.messages.append({'from':'bot','text':'(Demo reply) Thank you — please consult a professional for medical advice.'})
            st.rerun()   # ✅ updated (was st.experimental_rerun)


def page_menses():
    st.header('Menstrual Cycle Tracker')
    st.write('Log your menstrual cycle to get predictions. (Simplified demo)')
    user = st.session_state.current_user or {'name':'Guest','menstrualData':[]}
    with st.form('menses_form'):
        last_start = st.date_input('Last Period Start', value=datetime.date.today()-datetime.timedelta(days=12))
        cycle_len = st.selectbox('Cycle Length (days)', list(range(21,36)), index=7)
        symptoms = st.multiselect('Symptoms', ['Cramps','Bloating','Headache','Fatigue','Mood swings','Food cravings'])
        submitted = st.form_submit_button('Save Entry')
        if submitted:
            entry = {'date': last_start.isoformat(), 'cycle_len':int(cycle_len), 'symptoms':symptoms}
            if st.session_state.current_user:
                st.session_state.current_user.setdefault('menstrualData', []).insert(0, entry)
                save_user(st.session_state.current_user)
                st.success('Entry saved to your profile.')
            else:
                st.warning('Sign in to save entries.')
    # Simple prediction
    st.info('Next period predicted in  (demo): ' + str((last_start + datetime.timedelta(days=cycle_len) - datetime.date.today()).days) + ' days')

# Mental Health assessment mirroring the HTML's 14-question flow
def page_mental_health():
    st.header('Mental Health Assessment')
    st.write('Answer the 14 statements based on the last two weeks. Demo scoring and categories mirror the provided HTML logic.')
    questions = st.session_state.db['mentalHealthQuestions']
    # Determine which questions are reverse-scored (positive)
    positive_qs = [2,4,6,7,11,12,14]  # same as HTML
    cols = st.columns(1)
    responses = []
    with st.form('mh_form'):
        for idx, q in enumerate(questions, start=1):
            is_pos = idx in positive_qs
            st.markdown(f'**{idx}. {q}**')
            # options: 0..4 mapping depending on positive or negative
            if is_pos:
                # for positive questions we reverse the mapping to match HTML: (Always=0 ... Never=4)
                opt = st.radio('', ['Always','Often','Sometimes','Rarely','Never'], key=f'q{idx}')
                mapping = {'Always':0,'Often':1,'Sometimes':2,'Rarely':3,'Never':4}
            else:
                opt = st.radio('', ['Always','Often','Sometimes','Rarely','Never'], key=f'q{idx}')
                mapping = {'Always':4,'Often':3,'Sometimes':2,'Rarely':1,'Never':0}
            responses.append(mapping[opt])
        submitted = st.form_submit_button('Get Results')
        if submitted:
            total = sum(responses)
            # categories same as HTML thresholds
            if total <= 7:
                category = 'Normal'
                desc = "You're showing minimal signs of psychological distress."
                recs = ["Continue self-care","Maintain social connections","Regular physical activity","Practice mindfulness"] 
            elif total <= 10:
                category = 'Mild Distress'
                desc = 'Some mild symptoms. Manageable.'
                recs = ["Increase physical activity","Practice relaxation techniques","Connect with friends","Keep a mood journal"] 
            elif total <= 14:
                category = 'Moderate Distress'
                desc = 'Several symptoms affecting daily life. Consider professional support.'
                recs = ["Schedule appointment with mental health professional","Practice stress-reduction","Consistent sleep","Limit alcohol/caffeine"] 
            else:
                category = 'Severe Distress'
                desc = 'Significant symptoms impacting quality of life. Seek professional support.'
                recs = ["Consult a mental health professional","Reach out to trusted contacts","Consider crisis helpline if needed","Focus on basic self-care"] 
            # Save to user history if logged in
            assessment = {'date': datetime.date.today().isoformat(), 'score': total, 'category': category}
            if st.session_state.current_user:
                st.session_state.current_user.setdefault('mentalHealthAssessments', []).insert(0, assessment)
                save_user(st.session_state.current_user)
                st.success('Assessment saved to your profile.')
            st.subheader('Results')
            st.metric('Score', f'{total}/56')
            st.write('Category:', category)
            st.write(desc)
            st.write('Recommendations:')
            for r in recs:
                st.write('- ' + r)
            # show small chart of history
            history = (st.session_state.current_user.get('mentalHealthAssessments') if st.session_state.current_user else [])
            if history:
                df = pd.DataFrame(history).head(6)
                # convert score to percent of 56 for bar chart height
                df['pct'] = df['score'] / 56.0 * 100
                st.bar_chart(df.set_index('date')['pct'])
            else:
                st.info('No history to show.')

def page_login():
    st.header('Login')
    with st.form('login_form'):
        email = st.text_input('Email')
        password = st.text_input('Password', type='password')
        submitted = st.form_submit_button('Login')
        if submitted:
            ok = login(email,password)
            if ok:
                st.success('Logged in as ' + st.session_state.current_user['name'])
            else:
                st.error('Invalid credentials. Try user@example.com / password123')

def page_signup():
    st.header('Sign Up')
    with st.form('signup_form'):
        name = st.text_input('Full Name')
        email = st.text_input('Email')
        password = st.text_input('Password', type='password')
        submitted = st.form_submit_button('Create Account')
        if submitted:
            ok,msg = signup(name,email,password)
            if ok:
                st.success('Account created and logged in as ' + st.session_state.current_user['name'])
            else:
                st.error('Error: ' + msg)

def page_dashboard():
    if not st.session_state.current_user:
        st.warning('Please login to view dashboard.')
        return
    user = st.session_state.current_user
    st.header(f'Welcome back, {user["name"]}!')
    st.write('Quick actions:')
    c1,c2,c3,c4 = st.columns(4)

    c1.button('Health Analyzer', on_click=lambda: st.query_params.update({"page": "Analyzer"}))
    c2.button('AI Assistant', on_click=lambda: st.query_params.update({"page": "Chatbot"}))
    c3.button('Mental Health', on_click=lambda: st.query_params.update({"page": "Mental Health"}))
    c4.button('Menses', on_click=lambda: st.query_params.update({"page": "Menses"}))

    st.markdown('---')
    st.subheader('Your Health Tools')
    st.write('- Health Analyzer (upload)\n- AI Health Assistant (chat)\n- Mental Health Assessment\n- Menstrual Tracker')

    # show last 3 assessments if any
    if user.get('mentalHealthAssessments'):
        st.subheader('Recent Mental Health Assessments')
        for a in user['mentalHealthAssessments'][:3]:
            st.write(f"{a['date']} — Score: {a['score']} — {a['category']}")


def page_about():
    st.header('About AICURE')
    st.write('AICURE is an MVP inspired by a provided HTML UI. This Streamlit demo preserves core UI concepts and features, including mental health assessment, health analyzer placeholder, chatbot placeholder, and menses tracking.')
    st.write('The original HTML has been included under the static/ folder in the project.')

# Map page selection to function
page_map = {
    'Home': page_home,
    'Services': page_services,
    'Analyzer': page_analyzer,
    'Chatbot': page_chatbot,
    'Mental Health': page_mental_health,
    'Menses': page_menses,
    'Login': page_login,
    'Sign Up': page_signup,
    'Dashboard': page_dashboard,
    'About': page_about
}

# Execute selected page
page_map.get(page, page_home)()
