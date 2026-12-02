# Set up ChatGPT Business for a small team

A step-by-step checklist for an owner or office manager. It covers buying a workspace for 1 to 5
people, keeping your data private, and making sure AI asks before it sends, posts or pays.

- **Time needed:** about 45 minutes
- **Last checked:** December 2, 2026
- **Heads-up:** OpenAI changes these screens and prices often. If something here doesn't match
  what you see, trust the screen and check the [sources](#sources) at the end.

---

## What it costs

| Seat type | Billed monthly | Billed yearly | Who it's for |
| --- | --- | --- | --- |
| Standard | $25 per person per month | $20 per person per month | Almost everyone |
| Premium | $125 per person per month | $100 per person per month | Heavy daily users who keep hitting usage limits |

Source: [OpenAI Business FAQ](https://help.openai.com/en/articles/8542115-chatgpt-business-general-faq).

- Prices are in US dollars, and they vary by country.
- **You can start with 1 seat.** OpenAI's [sign-up help](https://help.openai.com/en/articles/8980713-signing-up-for-chatgpt-business)
  says so, and a 1-seat workspace went through checkout when we tested it on December 2, 2026.
  OpenAI's [pricing page](https://chatgpt.com/pricing) still says "starting at 2 users", but that
  wasn't enforced. Running the business alone? Buy 1 seat: **$20 a month billed yearly, or $25
  billed monthly.** Add staff seats when they need them.
- Some accounts are offered a **free month for up to 5 Standard seats** at sign-up. It needs a
  card, and it renews automatically unless you cancel ([OpenAI](https://help.openai.com/en/articles/8980713-signing-up-for-chatgpt-business)).
- **Paid extras:** past the included usage, ChatGPT can draw on paid workspace credits if your
  spending settings allow it (step 7) ([OpenAI](https://help.openai.com/en/articles/12003714)). The Word, Excel and PowerPoint add-in is
  billed by usage too ([OpenAI](https://help.openai.com/en/articles/20001526-chatgpt-for-word)).

---

## Before you start: decide these four things

- [ ] **Who owns the workspace.** The owner controls billing, seats and settings. Use a
  **business email** (you@yourbusiness.com), not a personal one, so the account stays with the business.
- [ ] **Who else needs a seat now.** Add seats later when you need them. Added seats are charged
  right away (prorated). Removing a person does **not** remove the paid seat; you reduce seats
  separately, from the next billing cycle ([OpenAI](https://help.openai.com/en/articles/8792536-manage-billing-on-chatgpt-team)).
- [ ] **Monthly or yearly.** Monthly costs more but lets you stop sooner. Try monthly first if you're unsure.
- [ ] **Where your data is stored.** You can only pick this **at checkout, for a new workspace**,
  and you can't change it later ([OpenAI](https://help.openai.com/en/articles/20001418-where-your-chatgpt-business-content-is-stored)). If you have no legal reason to keep data in a particular region,
  the default is fine.

---

## Step 1: Buy the workspace

- [ ] Go to **chatgpt.com/team-sign-up** and sign in with the owner's business email.
- [ ] Choose **Business**, the number of seats, and monthly or yearly billing.
- [ ] Make the data-storage choice now, if it's offered (see above).
- [ ] Enter payment details and finish checkout.

## Step 2: Keep your personal ChatGPT separate

If you already pay for ChatGPT Plus on the same email, you'll be asked whether to **merge** your
personal account into the business workspace.

- [ ] **Our advice: don't merge**, unless every chat you've ever had is about the business.
  - A merge moves **all** your personal chats, files, GPTs, projects and memory into the business
    workspace. You can't choose which ones.
  - It **can't be undone**.
  - Your Plus subscription is canceled with a prorated refund. If you pay through the App Store
    or Google Play, cancel it there yourself.
  - Source: [OpenAI](https://help.openai.com/en/articles/8801890-migrating-your-personal-workspace-to-chatgpt-business).

## Step 3: Invite your team

- [ ] Go to **Workspace settings > Members > Invite member** and type each person's work email.
- [ ] Give each person a role ([OpenAI](https://help.openai.com/en/articles/8542216-managing-members-seat-types-and-roles-in-chatgpt-business)):

| Role | Can do | Give it to |
| --- | --- | --- |
| Owner | Everything, including billing | You, plus ideally one trusted backup, so you're never locked out |
| Admin | Invite and remove people, change workspace settings and apps | A manager who helps run things |
| Member | Use ChatGPT, create GPTs, invite others | Everyone else |

- [ ] Note that members can invite other people while you have spare seats. Keep the seat
  count tight if that worries you.

## Step 4: Check your privacy settings

**Training:** OpenAI [says](https://openai.com/enterprise-privacy/) it doesn't train its models on Business workspace data by default.
There's nothing to switch off.

- [ ] Tell staff **not to send feedback** (thumbs up or down with comments) on chats that
  contain customer or private details. Feedback is one way data can be opted in to training.

**What the owner can see:** OpenAI's [help pages](https://help.openai.com/en/articles/8798634-managing-data-in-the-chatgpt-business-workspace) say admins can't see members' private chats by
default. Its [privacy page](https://openai.com/enterprise-privacy/) says Business admins can view, export and delete conversations.

- [ ] Play it safe: **tell staff to assume the owner can read workspace chats**, and to keep
  personal matters out of them.

**Shared links:** a link to a shared chat only opens for people in your workspace. You can't
turn sharing off for the whole workspace on this plan ([OpenAI](https://help.openai.com/en/articles/8798634-managing-data-in-the-chatgpt-business-workspace)).

- [ ] Show staff how to delete old links: **Settings > Data controls > Shared links > Manage**.

**Memory:** ChatGPT can remember things between chats.

- [ ] Each person should open memory in **Settings**, read what's saved, and delete anything
  private. Anyone who'd rather it remembered nothing can turn it off ([OpenAI](https://help.openai.com/en/articles/11391654-chatgpt-business-release-notes)).

## Step 5: Turn on "ask me first"

The biggest safety step. Make ChatGPT ask before it does anything that leaves the building.

- [ ] **Each person:** go to **Settings > Plugins > Permissions** and choose **Always ask**.
  The default, "Allow low-risk", lets some actions run without asking. Even on the default,
  ChatGPT asks before it:
  - sends an email or message;
  - creates, edits or deletes files or records;
  - changes sharing settings;
  - buys anything.

  Source: [OpenAI](https://help.openai.com/en/articles/20001495-managing-app-permissions-in-chatgpt).
- [ ] **Owner or admin:** go to **Workspace settings > Apps**. For each connected app (Gmail,
  Google Drive, Outlook, QuickBooks and so on), set the action control to **read-only** until
  you actually need ChatGPT to make changes there. Microsoft and Google apps start with writing
  turned off. Leave them that way for now ([OpenAI](https://help.openai.com/en/articles/11509118-admin-controls-security-and-compliance-in-apps-enterprise-edu-and-business)).
- [ ] **Owner or admin:** in the admin console under **Plugins**, install only the plugins you'll
  use. You can add more later.
- [ ] When you set up scheduled tasks or a "dot" (an always-on assistant), tell it in plain words:
  *"Draft it for me to review. Don't send it."* Scheduled tasks already pause before sending
  messages or changing outside data ([OpenAI](https://help.openai.com/en/articles/10291617-tasks-in-chatgpt)). Stopping a dot doesn't undo
  anything it has already done ([OpenAI](https://learn.chatgpt.com/docs/dots)).

## Step 6: Load your Business Brain into a shared Project

A Project keeps your business facts in one place so everyone's answers start from them.

- [ ] Fill in the **Business Brain** template:
  [templates/business-brain.md](https://github.com/UCS-MS/openai/blob/main/templates/business-brain.md).
- [ ] In ChatGPT, create a **Project**, for example "Our business". Upload the Business Brain
  file and paste its starter instructions into **Project settings > Instructions**.
- [ ] Share the project with your team. Give most people **Chat** access and keep **Edit** for
  whoever maintains the Business Brain.
- [ ] Limits: up to 40 files per project, uploaded at most 10 at a time ([OpenAI](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)).
- [ ] One catch: **scheduled tasks can't read project files**. If a scheduled task needs your
  business facts, paste the key ones into the task itself ([OpenAI](https://help.openai.com/en/articles/10291617-tasks-in-chatgpt)).

## Step 7: Put a cap on extra spending

- [ ] **Owner or admin:** find the **spending controls** in the admin console and set extra
  credit spending to **$0**, or a small monthly cap. Raise it only once you know you need more.
- [ ] Check usage after the first month. Move someone to a Premium seat only if they keep
  hitting limits.

## Step 8 (optional): Word, Excel, PowerPoint, Slack and Teams

- [ ] **Microsoft Office:** one ChatGPT add-in covers Word, Excel and PowerPoint. Your ChatGPT
  admin turns it on in the admin console, and whoever manages your Microsoft 365 must allow the
  add-in. It's billed by usage ([OpenAI](https://help.openai.com/en/articles/20001526-chatgpt-for-word)).
- [ ] **Slack or Microsoft Teams:** a ChatGPT owner or admin connects it under **Agents** in the
  admin console. Then your Slack or Teams admin approves and installs it ([OpenAI](https://help.openai.com/en/articles/20001538)).

---

## Check before you trust it

Run these five checks once setup is done.

1. **Log in as a staff member.** The workspace name should appear, and their chats should not
   mention anything from your personal account.
2. **Open Settings > Plugins > Permissions** on each person's account. It should say **Always ask**.
3. **Ask ChatGPT to email someone**, for example yourself, through a connected email app. It
   should stop and ask before sending.
4. **Share a test chat, then open the link in a private browser window** where you're not
   logged in. It should **not** open.
5. **Open Workspace settings > Billing.** Check the seat count, monthly or yearly billing, and
   any trial end date. Put the renewal date in your calendar.

## Next

- Write down the rules for your staff with the **staff AI-use policy** template:
  [templates/staff-ai-policy.md](https://github.com/UCS-MS/openai/blob/main/templates/staff-ai-policy.md).
- Watch for the "what never to paste into AI" video in this series.

---

## Sources

All checked December 2, 2026.

- [ChatGPT Business general FAQ](https://help.openai.com/en/articles/8542115-chatgpt-business-general-faq): prices, seat cap, roles, Pro users
- [Signing up for ChatGPT Business](https://help.openai.com/en/articles/8980713-signing-up-for-chatgpt-business): sign-up steps, 1-seat start, free trial
- [ChatGPT pricing](https://chatgpt.com/pricing): "starting at 2 users"
- [Manage billing](https://help.openai.com/en/articles/8792536-manage-billing-on-chatgpt-team): seat changes, invoices
- [Migrating your personal workspace](https://help.openai.com/en/articles/8801890-migrating-your-personal-workspace-to-chatgpt-business): merge rules
- [Managing members, seat types and roles](https://help.openai.com/en/articles/8542216-managing-members-seat-types-and-roles-in-chatgpt-business)
- [Managing data in the Business workspace](https://help.openai.com/en/articles/8798634-managing-data-in-the-chatgpt-business-workspace): admin visibility, shared links
- [Enterprise privacy](https://openai.com/enterprise-privacy/): training, admin access, SOC 2
- [Where your Business content is stored](https://help.openai.com/en/articles/20001418-where-your-chatgpt-business-content-is-stored)
- [Managing app permissions](https://help.openai.com/en/articles/20001495-managing-app-permissions-in-chatgpt)
- [Admin controls for apps](https://help.openai.com/en/articles/11509118-admin-controls-security-and-compliance-in-apps-enterprise-edu-and-business)
- [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)
- [Tasks in ChatGPT](https://help.openai.com/en/articles/10291617-tasks-in-chatgpt)
- [Dots](https://learn.chatgpt.com/docs/dots)
- [ChatGPT for Word](https://help.openai.com/en/articles/20001526-chatgpt-for-word)
- [ChatGPT Business release notes](https://help.openai.com/en/articles/11391654-chatgpt-business-release-notes)
- [ChatGPT Work and usage limits](https://help.openai.com/en/articles/12003714)
- [ChatGPT in Slack and Teams](https://help.openai.com/en/articles/20001538)

*Checklist by UCS · [github.com/UCS-MS/openai](https://github.com/UCS-MS/openai) · licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)*
