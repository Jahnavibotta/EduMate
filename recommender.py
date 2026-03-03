import pandas as pd

def recommend_domain(user_answers):
    # Simple content based scoring
    domain_score = {}

    for domain in user_answers:
        if domain in domain_score:
            domain_score[domain] += 1
        else:
            domain_score[domain] = 1

    # Return highest scored domain
    return max(domain_score, key=domain_score.get)


def recommend_mentors(domain):
    mentors = pd.read_csv("data/mentors.csv")
    return mentors[mentors["domain"] == domain]
