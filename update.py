import json, urllib.request

q = '''{matchedUser(username:"akshatbhardwaj27"){
 submitStatsGlobal{acSubmissionNum{difficulty count}}
 userCalendar{totalActiveDays submissionCalendar}
 badges{id}}}'''
req = urllib.request.Request("https://leetcode.com/graphql",
    data=json.dumps({"query": q}).encode(),
    headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0",
             "Referer": "https://leetcode.com"})
u = json.load(urllib.request.urlopen(req))["data"]["matchedUser"]
s = {x["difficulty"]: x["count"] for x in u["submitStatsGlobal"]["acSubmissionNum"]}
cal = u["userCalendar"]
s["subs"] = sum(json.loads(cal["submissionCalendar"]).values())
s["days"] = cal["totalActiveDays"]
s["badges"] = len(u["badges"])
with open("leetcode.json", "w") as f:
    json.dump(s, f)
