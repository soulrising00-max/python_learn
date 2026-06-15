# Day 10 Learn
# Topic: Sets and their practical use
# Study Task: Python docs — "Set Types". 20 min only. Spend remaining 10 min solving
# before reading further.

# in / not in
users = {"joy", "bran", "shawn"}
new_user = "bran"
if new_user in users:
    print("user already exists.")
elif new_user not in users:
    print("added")

# len()
countries = {"India", "USA", "India", "Japan", "USA"}
print(f"countires no: {len(countries)}")

# add()
endpoint = {"/users", "/orders"}
new_endpoint = "/products"
endpoint.add(new_endpoint)
print(endpoint)

# remove
tasks = {"backup", "deploy", "cleanup"}

completed = "deploy"
tasks.remove("deploy")
print(tasks)

# discard
words = {"spam", "offer", "free"}

remove_word = "click"
words.discard(remove_word)
print(words)

# union()/ |
admin = {"read", "write"}
editor = {"write", "delete"}
k = admin.union(editor)
print(k)
k1 = admin | editor
print(k1)

# intersection() / &
admin = {"read", "write", "delete"}
editor = {"read", "write"}
k3 = admin.intersection(editor)
print(k3)
k4 = admin & editor
print(k4)

# difference() / -
admin = {"read", "write", "delete"}
editor = {"read", "write"}
k5 = admin.difference(editor)
print(k5)
k6 = admin - editor
print(k6)

# copy
active_users = {"john", "alice", "bob"}
backup = active_users.copy()
backup.remove("alice")
print(backup)

# issubset() / <=
required = {"read", "write"}
user = {"read", "write", "delete"}
print(required.issubset(user))

# issuperset() / >=
admin = {"read", "write", "delete"}
editor = {"read", "write"}
print(admin.issuperset(editor))

# update() / |=
tags = {"python", "api"}
new_tags = {"backend", "fastapi"}
tags.update(new_tags)
print(tags)

# intersection_update() / &=
uploaded = {"pdf", "jpg", "exe"}
allowed = {"pdf", "jpg", "png"}
uploaded.intersection_update(allowed)
print(uploaded)

# difference_update() / -=
active = {"1.1.1.1", "2.2.2.2", "3.3.3.3"}
blocked = {"2.2.2.2"}
active.difference_update(blocked)
print(active)

# isdisjoint()
message_words = {"hello", "buy", "now"}
banned_words = {"spam", "scam"}
print(message_words.isdisjoint(banned_words))
