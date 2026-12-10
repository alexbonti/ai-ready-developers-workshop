# Edits Claude made in this lab

In order. Each shows the text it replaced and the new text.

## `.claude/settings.json` (step 032)

Before:

````text
      "Bash(git merge-base:*)"
    ]
  }
}
````

After:

````text
      "Bash(git merge-base:*)"
    ]
  },
  "hooks": {
    "SessionStart": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "bash scripts/probe.sh",
            "timeout": 30
          }
        ]
      }
    ]
  }
}
````
