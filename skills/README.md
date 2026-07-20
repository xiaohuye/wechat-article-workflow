# Skills

Optional Claude Code skills for streamlined workflow execution.

## What Are Skills?

Skills are structured prompt templates that can be invoked via `/skill-name` in Claude Code.

**Skills are OPTIONAL.** You can complete the entire workflow without them by:
- Manually providing the templates from `templates/`
- Describing each node's requirements in conversation
- Following `docs/workflow.md` step by step

## Available Skills (If You Want Them)

This workflow includes reference skill definitions:

### `gongzhonghao-orchestrator`
Coordinates the complete workflow from topic to delivery.

**Use when**: Starting a new article from scratch

**What it does**:
- Guides through intake mode decision
- Coordinates research → draft → review → title → visual → layout
- Ensures quality gates are checked

### `gongzhonghao-article-writer`
Assists with article drafting following style guidelines.

**Use when**: Writing the draft after article package is ready

**What it does**:
- Reads style-guide.md
- Implements Human Originality Rule
- Runs check_ai_flavor.py per section

### `gongzhonghao-article-reviewer`
Performs 8-dimension content review.

**Use when**: Draft is complete and needs review

**What it does**:
- Reviews in fresh context (important!)
- Scores 8 dimensions
- Freezes Approved Claims
- Outputs review.md

**Important**: This must run in a NEW session (not the writing session).

## How to Install (Claude Code)

If Claude Code supports custom skills in your version:

1. **Copy skill definitions**:
```bash
# The skill definitions are in skills/ directory
# Copy them to your Claude Code skills directory (platform-specific)
```

2. **Verify installation**:
```bash
# In Claude Code, type:
/help

# You should see the skills listed
```

3. **Invoke a skill**:
```bash
# In Claude Code conversation:
/gongzhonghao-orchestrator
```

## Skill Structure

Each skill directory contains:
```
skills/gongzhonghao-orchestrator/
├── SKILL.md              # Skill definition and instructions
└── README.md             # Skill documentation
```

## Alternative: Use Without Skills

If you don't want to install skills, just:

1. **Read the skill's SKILL.md** to understand what it does
2. **Copy its instructions** into your conversation with Claude
3. **Provide the template** from `templates/` for each node

Example conversation without skills:
```
User: I want to create a new article about [topic].
      Follow the workflow in docs/workflow.md.
      Start with intake mode decision.

Claude: [Follows workflow step by step]
```

## Customizing Skills

If you install skills and want to customize them:

1. Edit the `SKILL.md` file
2. Update instructions to match your style-guide.md
3. Add domain-specific checks
4. Reload skills in Claude Code (method varies by platform)

## Skills vs. Manual Workflow

| Approach | Pros | Cons |
|---|---|---|
| **With Skills** | - Faster invocation<br>- Consistent execution<br>- Team standardization | - Setup required<br>- Platform-specific |
| **Manual** | - No setup needed<br>- Works everywhere<br>- More flexible | - More typing<br>- Need to remember steps |

**Recommendation**: Start manual, add skills later if you find yourself repeating the same prompts.

## Contributing Skills

If you create useful skills for your domain:
1. Add them to `skills/`
2. Document what they do
3. Submit a PR to the main repo

See `CONTRIBUTING.md` for details.
