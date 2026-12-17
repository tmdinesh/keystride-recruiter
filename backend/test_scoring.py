import unittest
from matcher import calculate_skill_match, match_resume_to_jd


class ScoringTests(unittest.TestCase):
    def test_single_category_uses_full_scale(self):
        self.assertEqual(calculate_skill_match(['SQL'], ['sql'], []), 100)
        self.assertEqual(calculate_skill_match(['SQL'], [], ['SQL', 'Python']), 50)
        self.assertEqual(calculate_skill_match([], [], []), 100)

    def test_mixed_categories_and_education(self):
        resume = dict(skills=['Python', 'SQL', 'Docker'], experience_years=2,
                      education={'degree': 'B.Tech'})
        job = dict(must_have_skills=['Python', 'SQL'], good_to_have=['Docker', 'Redis'],
                   experience_range='3-5 years')
        result = match_resume_to_jd(resume, job)
        self.assertEqual(result['skill_match_score'], 85)
        self.assertEqual(result['education_score'], 75)
        self.assertEqual(result['overall_score'], 81)
