def create_customer_profile(name, email,
                             **extra_fields):
    profile = {"name": name, "email": email}
    profile.update(extra_fields)
    return profile

ccp=create_customer_profile(
    "Ananya Rao", "ananya@mail.com",
    city="Pune", loyalty_tier="Gold")
print(ccp)
