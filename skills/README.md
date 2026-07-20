# Skills

Optional Claude Code skills for streamlined workflow execution.

## What Are Skills?

Skills are structured prompt templates that can be invoked via `/skill-name` in Claude Code.

**Skills are OPTIONAL.** You can complete the entire workflow without them by:
- Manually providing the templates from `templates/`
- Describing each node's requirements in conversation
- Following `docs/workflow.md` step by step

## Skill Concepts (Not Included in This Template)

This template does **not include** actual skill definition files. Skills are optional, and you can create your own if needed.

**Three useful skill concepts** you might want to implement:

### 1. Workflow Orchestrator
Coordinates the complete workflow from topic to delivery.

**Use when**: Starting a new article from scratch

**What it should do**:
- Guide through intake mode decision
- Coordinate research → draft → review → title → visual → layout
- Ensure quality gates are checked

### 2. Article Writer Assistant
Assists with article drafting following style guidelines.

**Use when**: Writing the draft after article package is ready

**What it should do**:
- Read style-guide.md
- Implement Human Originality Rule
- Run check_ai_flavor.py per section

### 3. Content Reviewer
Performs 8-dimension content review.

**Use when**: Draft is complete and needs review

**What it should do**:
- Review in fresh context (important!)
- Score 8 dimensions
- Freeze Approved Claims
- Output review.md

**Important**: This must run in a NEW session (not the writing session).

---

**Note**: These are conceptual descriptions. You can implement them as Claude Code skills, or simply follow the workflow manually using the templates and documentation.

## How to Create Your Own Skills (Optional)

If you want to create skills for Claude Code:

1. **Create skill directories**:
```bash
mkdir -p skills/workflow-orchestrator
mkdir -p skills/article-writer
mkdir -p skills/content-reviewer
```

2. **Write skill definitions**:
Create `SKILL.md` in each directory with:
- Skill instructions
- Templates to use
- Quality checks to run
- Output format

3. **Install to Claude Code**:
Copy the skill directories to your Claude Code skills directory (platform-specific)

4. **Verify and use**:
```bash
# In Claude Code, type:
/help

# You should see your skills listed
# Then invoke with:
/workflow-orchestrator
```

## Skill Structure (If You Create Them)

If you decide to create skills, each should contain:
```
skills/your-skill-name/
├── SKILL.md              # Skill definition and instructions
└── README.md             # Skill documentation (optional)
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
