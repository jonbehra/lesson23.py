import streamlit as st
import requests
import pandas as pd

st.title("Project Management App")

st.header("Add Developer")
dev_name = st.text_input("Developer Name")
dev_experience = st.number_input("Experience (Years)" , min_value=0, max_value=50, value=0)

if st.button ("Create Developer"):
    dev_data = {"name" : dev_name, "experiece" : dev_experience}
    response = requests.post("http://localhost:8000/developers/", json = dev_data)
    st.json(response.json())

st.header("Add Project")
proj_title = st.text_input("Project title")
proj_desc = st.text_area("Project Desc")
proj_lang = st.text_input("Languages Used")
lead_dev_name = st.text_input("Lead Developer Name")
lead_dev_exp = st.number_input("Lead Developer Experience", min_value=0, max_value=50, value=0)

if st.button("Create Project"):
    lead_dev_data = {"name": lead_dev_name , 'Experience': lead_dev_exp}
    proj_data = {
        "title" : proj_title,
        "project description" : proj_desc,
        "languages" : proj_lang.split(","),
        "Lead Devs" : lead_dev_data

    }

    response = requests.post("http://localhost:8000/developers/", json = proj_data)
    st.json(response.json())

st.header("Project Dashboard")

if st.button("Get Projects"):
    response = requests.get("http://localhost:8000/projects/")
    proj_data = response.json()['projects']

    if project_data:
        project_df = pd.DataFrame(project_data)


        st.subheader("Project Overview")
        st.dataframe(project_df)


        st.subheader("Project Details")
        for projecr in project_data:
            st.markdown(f"Title {project['title']}")
            st.markdown(f"Disc {project['description']}")
            st.markdown(f"languages {project['languages']}")
            st.markdown(f"Lead Developer {project['lead_developer']['name']} with")
            st.markdown(f"Title {project['title']} with {project['lead_developer']['experience'] years of experience}")

        else:
            st.warning("No projects found")
