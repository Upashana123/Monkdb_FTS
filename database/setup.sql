CREATE TABLE resumes (
    id SERIAL PRIMARY KEY,
    name TEXT,
    experience_years INT,
    resume_text TEXT,
    INDEX resume_ft USING FULLTEXT (resume_text)
    WITH (analyzer = 'english')
);

INSERT INTO
    resumes (
        name,
        experience_years,
        resume_text
    )
VALUES (
        'Yash Khemka',
        3,
        'Python developer with experience in machine learning, pandas, numpy, scikit-learn.'
    ),
    (
        'Upashana Chatterjee',
        2,
        'React developer skilled in frontend development, JavaScript, hooks, state.'
    ),
    (
        'Biswa Rajan',
        4,
        'Cloud engineer with AWS, Kubernetes, Docker, microservices, CI/CD.'
    ),
    (
        'Devansh',
        1,
        'Entry data analyst with SQL, Excel, Tableau and basic Python.'
    );