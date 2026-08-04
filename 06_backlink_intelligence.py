print("=" * 60)
print("Backlink Intelligence Engine Started")


RULES = {

    "linkedin.com": {
        "Platform": "LinkedIn",
        "Category": "Profile Platform",
        "Action": "Create Company Profile",
        "Submission": "Profile Creation",
        "Automation": "Yes",
        "Priority": 5
    },

    "github.com": {
        "Platform": "GitHub",
        "Category": "Developer Platform",
        "Action": "Create Repository",
        "Submission": "Repository",
        "Automation": "Yes",
        "Priority": 5
    },

    "medium.com": {
        "Platform": "Medium",
        "Category": "Article Publishing",
        "Action": "Publish Article",
        "Submission": "Article Publishing",
        "Automation": "Yes",
        "Priority": 4
    }

}