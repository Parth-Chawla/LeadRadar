# LinkedIn Dataset → Master Dataset Mapping

| LinkedIn Column | Master Entity | Master Field | Notes |
|-----------------|---------------|--------------|-------|
| job_id | Job | job_id | Direct Mapping |
| company_id | Company | company_id | Foreign Key |
| title | Job | title | Direct Mapping |
| description | Job | description | Direct Mapping |
| max_salary | Job | max_salary | Direct Mapping |
| med_salary | Job | med_salary | Direct Mapping |
| min_salary | Job | min_salary | Direct Mapping |
| pay_period | Job | pay_period | Direct Mapping |
| formatted_work_type | Job | work_type | Rename |
| location | Job | location | Direct Mapping |
| applies | Job | applies | Direct Mapping |
| original_listed_time | Job | listed_time | Rename |
| remote_allowed | Job | remote_allowed | Direct Mapping |
| views | Job | views | Direct Mapping |
| job_posting_url | Job | job_url | Rename |
| application_url | Job | application_url | Direct Mapping |
| application_type | Job | application_type | Direct Mapping |
| expiry | Job | expiry | Direct Mapping |
| closed_time | Job | closed_time | Direct Mapping |
| formatted_experience_level | Experience | experience_level | Rename |
| skills_desc | Skill | skill_name | AI Extraction |
| listed_time | Job | listed_time | Direct Mapping |
| posting_domain | Metadata | source_dataset | Store Source |
| sponsored | Job | sponsored | Direct Mapping |
| work_type | Experience | work_type | Direct Mapping |
| currency | Job | currency | Direct Mapping |
| compensation_type | Job | compensation_type | Direct Mapping |