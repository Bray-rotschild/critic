<p align="center">
  <img src="assets/banner.svg" alt="/critic tells you what's weak and how to make it better" width="100%">
</p>

**English** · [Русский](README.ru.md)

A critic for [Claude Code](https://claude.com/claude-code). Hand it a decision, a plan, an idea, a script or a finished video. It finds the weak spots, offers ready replacements and checks the facts against sources. It answers in your language.

**[Install](#install)** · **[Use it](#use-it)** · **[Example](#example)** · **[Your own rules](#your-own-rules)** · **[Troubleshooting](#troubleshooting)**

## What it does

| You give it | You get |
|---|---|
| **A decision, plan or idea** | A verdict, the main risks, three improvements and a corrected step-by-step plan |
| **A script** | A review of the facts, opening, jokes and ending, ready lines, and a new version of the file |
| **A video** | A review of the picture and sound, with timestamped fixes |

It doesn't nitpick to look strict: good work gets READY the first time.

## Install

You need Claude Code. Pick one way.

**Windows, PowerShell**

```powershell
git clone https://github.com/Bray-rotschild/critic "$HOME\.claude\skills\critic"
```

**macOS and Linux**

```bash
git clone https://github.com/Bray-rotschild/critic ~/.claude/skills/critic
```

**Without git**

1. On this page click **Code**, then **Download ZIP**.
2. Unzip it and rename the folder `critic-main` to `critic`.
3. Put it in `.claude/skills` inside your home folder. Create that folder if it isn't there.

You should end up with `.claude/skills/critic/SKILL.md`. Open a new Claude Code session and type `/critic`.

## Use it

```text
/critic I want to spend my whole budget on ads and finish the game later
/critic plan.md
/critic video.mp4
```

Type just `/critic` and it reviews the latest decision in the conversation, even one Claude suggested itself.

Plain words work too: "poke holes in this", "should I do this", "how do I make this better".

### Verdicts

| Decisions | Scripts and videos | Meaning |
|---|---|---|
| **GO** | **READY** | No serious problems |
| **FIX FIRST** | **NEEDS FIXES** | The core idea works, some things need fixing |
| **DON'T** | **START OVER** | The idea is weak or the risk is too high, and here is what to do instead |

## Example

Request: "I'll spend all 50 dollars on ads for my Roblox game and finish the game once players come."

Answer, shortened and translated:

> **Verdict: FIX FIRST.** The order is wrong: ads bring people in once, and an unfinished game won't keep them.
>
> **How to make it better**
> 1. Give the game to five people who have never seen it. Write down the minute each one quits. It's free.
> 2. Run a 10 dollar test ad with two different pictures.
> 3. Spend the other 40 only if players stay and come back.

## What it won't do

- **Change your file.** A corrected script or plan is saved next to it, for example `plan.v2.md`.
- **Rebuild videos or publish anything.** It lists the fixes, you decide.
- **Promise success.** What it couldn't check is marked "not verified".
- **Look for bugs in code.**

This is an AI's opinion. For serious money, health or legal questions, ask a professional.

## Your own rules

You can teach the critic your characters, limits and no-gos. Create `local/LOCAL.md` in the skill's folder:

```markdown
# My rules
- The main character never swears or gives health advice.
- Videos are 45 seconds at most.
- I can make three episodes a week.
```

These rules outrank the general ones. The `local` folder is in `.gitignore`, so it stays out of git.

## For videos

Decisions and scripts work right away. For videos, install [Python 3](https://www.python.org/downloads/) and [ffmpeg](https://ffmpeg.org/download.html).

Speech transcripts are optional. They need `whisper-cli` from [whisper.cpp](https://github.com/ggml-org/whisper.cpp) and a model. Put the path to the model in the `WHISPER_MODEL` variable.

## Update or remove

If you installed with git:

```text
git -C PATH_TO_THE_SKILL pull
```

To remove it, delete `.claude/skills/critic`. If there is a `local` folder inside, save your rules first.

## Troubleshooting

| Problem | What to check |
|---|---|
| No `/critic` command | Open a new session. The file must be exactly at `.claude/skills/critic/SKILL.md`, with no extra folder in between |
| "Not found: ffmpeg" | Install ffmpeg and restart the terminal |
| "Python not found" | Install Python 3. Claude Code can also use `py` or `python3` |
| No transcript | Check `whisper-cli` and the path in `WHISPER_MODEL` |
| Facts are "not verified" | Allow Claude Code to search the web |

Found a bug or have an idea? Open an [issue](https://github.com/Bray-rotschild/critic/issues).

## License

[MIT](LICENSE). Use it, change it and share it, just keep the license notice.
