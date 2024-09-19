create table user (
    id integer primary key,
    email text unique,
    password_hash text,
    first_name text,
    last_name text,
    role_id integer references role(id),
    birth_date date,
    birth_time time,
    location text,
    mbti_profile json,
    numerology_profile json,
    astrology_profile json,
    iching_progress json,
    created_at timestamp default current_timestamp,
    updated_at timestamp default current_timestamp
);

create table role (
    id integer primary key,
    name text
);

create table chart (
    id integer primary key,
    user_id integer references user(id),
    recipient_email text,
    chart_type text,
    access_link text,
    used boolean default false,
    created_at timestamp default current_timestamp,
    updated_at timestamp default current_timestamp
);

create table item (
    id integer primary key,
    name text,
    description text,
    price real,
    category text,
    created_at timestamp default current_timestamp,
    updated_at timestamp default current_timestamp
);

create table subscription (
    id integer primary key,
    user_id integer references user(id),
    level text,
    start_date date,
    end_date date,
    created_at timestamp default current_timestamp,
    updated_at timestamp default current_timestamp
);

create table reading (
    id integer primary key,
    user_id integer references user(id),
    reading_type text,
    details json,
    reading_time timestamp,
    created_at timestamp default current_timestamp,
    updated_at timestamp default current_timestamp
);

create table support_ticket (
    id integer primary key,
    user_id integer references user(id),
    issue text,
    status text,
    ai_response text,
    created_at timestamp default current_timestamp,
    updated_at timestamp default current_timestamp
);

create table parlor (
    id integer primary key,
    user_id integer references user(id),
    title text,
    content text,
    access_level text,
    created_at timestamp default current_timestamp,
    updated_at timestamp default current_timestamp
);

create table mbti_test (
    id integer primary key,
    name text,
    description text,
    created_at timestamp default current_timestamp,
    updated_at timestamp default current_timestamp
);

create table mbti_question (
    id integer primary key,
    mbti_test_id integer references mbti_test(id),
    question_text text,
    choices json,
    created_at timestamp default current_timestamp,
    updated_at timestamp default current_timestamp
);

create table mbti_result (
    id integer primary key,
    user_id integer references user(id),
    mbti_test_id integer references mbti_test(id),
    result text,
    details json,
    created_at timestamp default current_timestamp,
    updated_at timestamp default current_timestamp
);

create table astrology_chart (
    id integer primary key,
    user_id integer references user(id),
    birth_date date,
    birth_time time,
    location text,
    chart_data json,
    created_at timestamp default current_timestamp,
    updated_at timestamp default current_timestamp
);