# LeadRadar Master Dataset

This document defines the unified schema used by LeadRadar. Every external data source (LinkedIn, Stack Overflow, GitHub, Reddit, Internshala, Wellfound) will be transformed into this schema.

---

# Entity 1: Job

| Field | Data Type | Description | Source |
|--------|-----------|-------------|--------|
| job_id | String | Unique identifier of the job posting | LinkedIn |
| title | String | Job title | LinkedIn |
| description | Text | Complete job description | LinkedIn |
| company_id | String | Company offering the job | LinkedIn |
| location | String | Job location | LinkedIn |
| work_type | String | Full-time, Part-time, Internship, Contract, etc. | LinkedIn |
| remote_allowed | Boolean | Whether remote work is allowed | LinkedIn |
| experience_level | String | Entry, Mid, Senior, etc. | LinkedIn |
| min_salary | Float | Minimum salary | LinkedIn |
| med_salary | Float | Median salary | LinkedIn |
| max_salary | Float | Maximum salary | LinkedIn |
| pay_period | String | Hourly, Monthly, Yearly | LinkedIn |
| currency | String | Salary currency | LinkedIn |
| compensation_type | String | Base salary, Total compensation, etc. | LinkedIn |
| applies | Integer | Number of applications | LinkedIn |
| views | Integer | Number of views | LinkedIn |
| job_url | String | LinkedIn job posting URL | LinkedIn |
| application_url | String | Direct application URL | LinkedIn |
| application_type | String | Easy Apply, External, etc. | LinkedIn |
| expiry | Datetime | Job expiry date/time | LinkedIn |
| closed_time | Datetime | Time when the posting was closed | LinkedIn |
| listed_time | Datetime | Original listing timestamp | LinkedIn |
| sponsored | Boolean | Whether the job is sponsored | LinkedIn |
---

# Entity 2: Company

| Field | Data Type | Description | Source |
|--------|-----------|-------------|--------|
| company_id | String | Unique company identifier | LinkedIn |
| company_name | String | Company name | LinkedIn |
| description | Text | Company description | LinkedIn |
| company_size | String | Company size | LinkedIn |
| industry | String | Industry of the company | LinkedIn |
| speciality | String | Company specialization | LinkedIn |
| employee_count | Integer | Number of employees | LinkedIn |
| follower_count | Integer | LinkedIn followers | LinkedIn |
| city | String | Company city | LinkedIn |
| state | String | Company state | LinkedIn |
| country | String | Company country | LinkedIn |
| zip_code | String | Postal code | LinkedIn |
| address | String | Company address | LinkedIn |
| website | String | Company website | LinkedIn |
| time_recorded | Datetime | Timestamp of company statistics | LinkedIn |

---

# Entity 3: Developer

| Field | Data Type | Description | Source |
|--------|-----------|-------------|--------|
| developer_id | String | Unique developer identifier | System |
| age | Integer | Developer age | Stack Overflow |
| country | String | Country of residence | Stack Overflow |
| employment | String | Employment status | Stack Overflow |
| remote_work | String | Remote/Hybrid/On-site | Stack Overflow |
| developer_role | String | Primary developer role | Stack Overflow |
| coding_experience | String | Years of coding experience | Stack Overflow |
| professional_experience | String | Years of professional experience | Stack Overflow |
| education_level | String | Highest education completed | Stack Overflow |
| organization_size | String | Organization size | Stack Overflow |
| annual_salary | Float | Annual salary | Stack Overflow |
| currency | String | Salary currency | Stack Overflow |
---

# Entity 4: Skill
| Field | Data Type | Description | Source |
|--------|-----------|-------------|--------|
| skill_id | String | Unique skill identifier | System |
| skill_name | String | Name of the skill | LinkedIn, Stack Overflow, GitHub |
| skill_category | String | Programming, Database, Cloud, AI, etc. | System |
| skill_level | String | Beginner, Intermediate, Advanced (if available) | AI |
| demand_score | Float | Market demand score | AI |
| frequency | Integer | Number of occurrences across datasets | System |
| source | String | Dataset where the skill was found | All Sources |
---

# Entity 5: Education

| Field | Data Type | Description | Source |
|--------|-----------|-------------|--------|
| education_id | String | Unique education record ID | System |
| degree | String | Degree name | Stack Overflow |
| field_of_study | String | Major/Branch | Stack Overflow |
| education_level | String | Highest education completed | Stack Overflow |

---

# Entity 6: Experience
| Field | Data Type | Description | Source |
|--------|-----------|-------------|--------|
| experience_id | String | Unique experience record ID | System |
| experience_level | String | Entry, Mid, Senior | LinkedIn, Stack Overflow |
| years_of_experience | Float | Total years of experience | Stack Overflow |
| current_role | String | Current professional role | Stack Overflow |
| work_type | String | Full-time, Part-time, Contract, Internship | LinkedIn |
| remote_preference | String | Remote, Hybrid, On-site | LinkedIn, Stack Overflow |

# Entity 7: Community

| Field | Data Type | Description | Source |
|--------|-----------|-------------|--------|
| community_id | String | Unique community record ID | System |
| platform | String | Reddit, GitHub | Reddit, GitHub |
| username | String | Username on the platform | Reddit, GitHub |
| post_title | String | Title of the post | Reddit |
| post_content | Text | Content of the post | Reddit |
| sentiment_score | Float | AI sentiment score | AI |
| topic | String | Main discussion topic | AI |
| created_at | Datetime | Post creation time | Reddit |

# Entity 8: Metadata
| Field | Data Type | Description | Source |
|--------|-----------|-------------|--------|
| record_id | String | Internal unique record ID | System |
| source_dataset | String | Dataset from which the record originated | System |
| source_file | String | Original file name | System |
| ingestion_date | Datetime | Date of data ingestion | System |
| last_updated | Datetime | Last update timestamp | System |
| data_quality_score | Float | Quality score assigned during ETL | System |
| processing_status | String | Raw, Validated, Processed, Master | System |