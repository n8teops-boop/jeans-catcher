def filter_jeans(jeans_listings, user_preferences):
    matches = []
    for listing in jeans_listings:
        if (
            listing["price"] <= user_preferences["budget"]
            and (not user_preferences["waist"] or listing["waist"] in user_preferences["waist"])
            and (not user_preferences["preferred jeans"] or listing["fit"] in user_preferences["preferred jeans"])
            and (listing["gender"] == user_preferences["gender"] or user_preferences["gender"] == "both")
        ):
            matches.append(listing)

    return matches
