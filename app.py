import streamlit as st
import pandas as pd
import pickle

movie_dict=pickle.load(open('movies_dict.pkl','rb'))
distance_mat=pickle.load(open('distance_mat.pkl','rb'))

movies = pd.DataFrame(movie_dict)


def srch(x):
    i=movies[movies['title']==x].index[0]
    l=distance_mat[i]
    sort_l=sorted(list(enumerate(l)),reverse=True,key=lambda x:x[1])
    rec_l=sort_l[0:10]
    answer=[]
    for i in rec_l:
        answer.append(movies['title'][i[0]])
    return answer


st.title('Ted_Talks recommender system')

selected_name = st.selectbox(
    'how would',
    movies['title'].values
)

if st.button('Recommend'):
    recommendations=srch(selected_name)
    for i in recommendations:
        st.write(i)