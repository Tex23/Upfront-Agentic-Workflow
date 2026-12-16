# Project board setup

How to set up the GitHub Projects board for this repository. Replace `<OWNER>` with your GitHub user or organisation and `<OWNER>/<REPO>` with your repository before you run anything.

The board has one single-select field, **Status**, with four options in this order: **Backlog**, **Staged**, **Checking**, **Applied**. They follow the rule-change relay: a change waits in Backlog, is written to a staging folder (Staged), is checked by the quality manager (Checking), and is applied to the live files after a PASS (Applied).

The GitHub connector used by the agents has no Projects tools, so a person runs these steps. Nothing here is automatic.

## Seed items

These are neutral examples. Replace them with your own work.

| Title | Body | Status |
|---|---|---|
| Example: rule change on hold | An example rule change that is waiting on the owner. On hold. | Backlog |
| Example: master guide update | An example master guide update, staged for the quality manager. | Backlog |
| Example: recheck a built page after a fresh export | Recheck one built page after a fresh export. | Backlog |
| Example: new client setup | Fill the client style sheet and create the client's own master guide. | Backlog |
| Example: listing description due by a date | Write a business-listing description. Due before the agreed date. | Backlog |

## A. With the gh command line

Checked against gh `2.103.0` (`gh project --help`). Needs `gh` signed in to your account.

1. Add the `project` scope to the gh login (a browser window asks you to confirm):

```bash
gh auth refresh -s project
```

2. Create the project and note its number (the `number` in the output):

```bash
gh project create --owner <OWNER> --title "Page workflow board" --format json --jq .number
```

Put that number in a shell variable for the next steps, for example:

```bash
N=1
```

3. Look at the fields the new project already has:

```bash
gh project field-list "$N" --owner <OWNER>
```

4. Create the Status field with the four options:

```bash
gh project field-create "$N" --owner <OWNER> --name "Status" --data-type SINGLE_SELECT --single-select-options "Backlog,Staged,Checking,Applied"
```

If step 3 already listed a field named **Status** (GitHub can add one to new projects, with Todo / In Progress / Done) and step 4 says the name is taken, do not make a second field. Change that field's options in the browser instead (section B, step 5), then go on to step 5 here.

5. Read the ids the item commands need:

```bash
PROJECT_ID=$(gh project view "$N" --owner <OWNER> --format json --jq .id)
FIELD_ID=$(gh project field-list "$N" --owner <OWNER> --format json --jq '.fields[] | select(.name=="Status") | .id')
OPT_BACKLOG=$(gh project field-list "$N" --owner <OWNER> --format json --jq '.fields[] | select(.name=="Status") | .options[] | select(.name=="Backlog") | .id')
echo "$PROJECT_ID $FIELD_ID $OPT_BACKLOG"
```

All three must print a value. If one is empty, stop and check step 4.

6. Create each seed item as a draft issue and set its Status to Backlog:

```bash
ITEM_ID=$(gh project item-create "$N" --owner <OWNER> --title "Example: rule change on hold" --body "An example rule change that is waiting on the owner. On hold." --format json --jq .id)
gh project item-edit --id "$ITEM_ID" --project-id "$PROJECT_ID" --field-id "$FIELD_ID" --single-select-option-id "$OPT_BACKLOG"

ITEM_ID=$(gh project item-create "$N" --owner <OWNER> --title "Example: master guide update" --body "An example master guide update, staged for the quality manager." --format json --jq .id)
gh project item-edit --id "$ITEM_ID" --project-id "$PROJECT_ID" --field-id "$FIELD_ID" --single-select-option-id "$OPT_BACKLOG"

ITEM_ID=$(gh project item-create "$N" --owner <OWNER> --title "Example: recheck a built page after a fresh export" --body "Recheck one built page after a fresh export." --format json --jq .id)
gh project item-edit --id "$ITEM_ID" --project-id "$PROJECT_ID" --field-id "$FIELD_ID" --single-select-option-id "$OPT_BACKLOG"

ITEM_ID=$(gh project item-create "$N" --owner <OWNER> --title "Example: new client setup" --body "Fill the client style sheet and create the client's own master guide." --format json --jq .id)
gh project item-edit --id "$ITEM_ID" --project-id "$PROJECT_ID" --field-id "$FIELD_ID" --single-select-option-id "$OPT_BACKLOG"

ITEM_ID=$(gh project item-create "$N" --owner <OWNER> --title "Example: listing description due by a date" --body "Write a business-listing description. Due before the agreed date." --format json --jq .id)
gh project item-edit --id "$ITEM_ID" --project-id "$PROJECT_ID" --field-id "$FIELD_ID" --single-select-option-id "$OPT_BACKLOG"
```

7. Link the project to the repository, so it shows on the repository's Projects tab:

```bash
gh project link "$N" --owner <OWNER> --repo <OWNER>/<REPO>
```

8. Check the result:

```bash
gh project item-list "$N" --owner <OWNER>
```

## B. With web clicks

1. On GitHub, click your profile picture (top right), then **Your projects**. For an organisation, open the organisation page and click **Projects**.
2. Click **New project**. Choose the **Board** layout, name it **Page workflow board**, and click **Create project**.
3. If GitHub asks for a template, pick **Board** (or start blank).
4. If the board has no Status field: click **+** beside the last column header (or open **Settings** from the `...` menu, top right), then **New field**. Name it **Status**, choose **Single select**, add the options **Backlog**, **Staged**, **Checking**, **Applied** in that order, and click **Save**.
5. If the board already has a **Status** field (Todo / In Progress / Done): open the project's `...` menu, then **Settings**, click **Status**, rename the options to **Backlog**, **Staged**, **Checking**, delete the spare one, add **Applied**, and keep the order Backlog, Staged, Checking, Applied. Rename, do not delete, any option that already has items in it.
6. In **Settings**, set the board to group its columns by **Status**, if it does not already.
7. For each seed item: in the **Backlog** column click **+ Add item**, type the title and press Enter. Click the new card, click **Edit** on the body, paste the body text from the seed table, and save. Check that its Status says **Backlog**.
8. Open the repository, click the **Projects** tab, then **Link a project**, and pick **Page workflow board**.

## Comments

- Seed items are draft issues. Turn one into a real issue later from its card menu (**Convert to issue**) when work starts.
- `gh project item-create` does not take a Status value, which is why step 6 sets it with `item-edit`.
