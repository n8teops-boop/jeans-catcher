from filters import filter_jeans
from listings import jeans_listings

def test_budget_filter():
   user_preferences = {"budget": 45,
                       "waist": [],
                       "preferred jeans": [],
                       "gender": "both"}
   matches = filter_jeans(jeans_listings, user_preferences)
   assert len(matches) == 4

def test_no_matches():
   user_preferences = {"budget": 10,
                          "waist": [],
                          "preferred jeans": [],
                          "gender": "both"}
   matches = filter_jeans(jeans_listings, user_preferences)
   assert matches == []

def test_optional_filters():
   user_preferences = {"budget": 1000,
                          "waist": [],
                          "preferred jeans": [],
                          "gender": "both"}
   matches = filter_jeans(jeans_listings, user_preferences)
   assert matches == jeans_listings