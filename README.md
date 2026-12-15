# Fedi Anime Awards

The goal of the project is to provide the [!anime](https://ani.social/c/anime) community with a platform for voting on the best anime of the year.

The process is divided into two phases: the nomination phase and the finals. During the nomination phase, users select, from a pool of approximately 320 of the best anime of the year, the titles most deserving of advancing to the finals across several categories. Each user may select up to 5 entries per category.

This is followed by the final round of voting, in which a single winner is chosen for each category.

Participation requires users to verify their identity using a threadiverse account (Lemmy/Piefed/Mbin).

<img width="400" height="500" alt="fedi-awards-tutorial-2" src="https://github.com/user-attachments/assets/a6be9ba2-1737-4024-8795-15cfa98eb6a3" />

## Installation

```bash
git clone https://github.com/pkorba/fedi-anime-awards.git
cd fedi-anime-awards
```

Then change the contents of `.env.example` file according to the following configuration section, and rename the file to `.env`

```bash
# Build and run
docker compose up -d --build
```

## How to run once installed

```bash
# Run
docker compose up -d

# Shut down
docker compose down
```

## Configuration

Make sure to replace every `{{ variable }}` in `.env` and `Caddyfile` before proceeding with the setup. 

The `.env` file contains following environment variables that need to be set.

|ENV_VAR|type|description|
|----------------------------------|-------------|-----------|
|`DJANGO_SUPERUSER_USERNAME`       |`string`     |During the first run the app uses this var to create superuser (username).             |
|`DJANGO_SUPERUSER_PASSWORD`       |`string`     |During the first run the app uses this var to create superuser (password).<br/>Make sure it's long and complex. The admin panel is exposed to the internet.             |
|`DJANGO_SECRET_KEY`       |`string`     |This value is the key to securing signed data. Make sure it's long and complex.            |
|`DEBUG`       |`bool`     |`True` to enable debug mode. Set to `False` for production environment.            |
|`ALLOWED_HOSTS`       |`string`     |A list of strings representing the host/domain names that this Django site can serve. This is a security measure to prevent HTTP Host header attacks, which are possible even under many seemingly-safe web server configurations             |
|`CSRF_TRUSTED_ORIGINS`       |`string`     |A list of trusted origins for unsafe requests (e.g. POST).             |
|`SQLITE_PATH`       |`string`     |Database path             |
|`LEMMY_INSTANCE`       |`string`     |Instance of the Lemmy bot account that is used to send private messages to users of the website.             |
|`LEMMY_USERNAME`       |`string`     |Username (without `@instance.tld` part) of the Lemmy bot account that is used to send private messages to users of the website.             |
|`LEMMY_PASSWORD`       |`string`     |Password of the Lemmy bot account that is used to send private messages to users of the website.             |
|`LEMMY_COMMUNITY_ID`                       |`int`             |`community_view.community.id` from `/api/v3/community`. Upon user registration, the community with this ID will be checked to see if a ban has been imposed on the user.                                                                                                             |
|`FEDI_ANIME_AWARDS_URL`       |`string`     |The address of a website that will be attached to private messages sent to Threadiverse users.             |
|`CONTACT_URL`       |`string`     |Administrator's contact link (visible in ToS and Privacy Policy), e.g. link to a Lemmy profile.             |
|`CONTACT_USERNAME`       |`string`     |Administrator's contact username (visible in ToS and Privacy Policy). This is what `CONTACT_URL` will look to the users.             |
|`SECURE_SSL_REDIRECT`       |`bool`     |If `True`, redirects all non-HTTPS requests to HTTPS.             |
|`SESSION_COOKIE_SECURE`       |`bool`     |Whether to use a secure cookie for the session cookie. If this is set to `True`, the cookie will be marked as “secure”, which means browsers may ensure that the cookie is only sent under an HTTPS connection.             |
|`CSRF_COOKIE_SECURE`       |`bool`     |Whether to use a secure cookie for the CSRF cookie. If this is set to `True`, the cookie will be marked as “secure”, which means browsers may ensure that the cookie is only sent with an HTTPS connection.             |

Changing the `SQLITE_PATH` requires correcting `compose.yaml` and `Dockerfile` to reflect those changes.

In `Caddyfile` replace `{{ website_main_host }}` with your website's domain name (e.g. `example.com`)

## Admin workflow

The functionality of the admin panel is currently quite limited and assumes a certain number of best practices. Below, I explain the database structure and list the steps an administrator should take after configuring the application to conduct voting.

### TL;DR
- Go to `/admin/polls/`
- In 'AniList year' choose a year and click `Populate the database`
- Wait 5-10 minutes while it downloads all the data (refresh the page to see if import is still running)
- Add missing stuff, remove unwanted stuff (better read that one)
- `signups enabled` -> `True` and `voting enabled` -> `True`
- Enable finals with `Switch to Finals` button
- If you need to ban someone already, this is the time to do it
- Save nomination results permanently using `Save nomination results` button
- Add missing pictures for Characters, People, and Music
- `voting enabled` -> `True` again
- `Save final results & finish`
- Verify it saved correctly (check `Results from previous editions` and user `History`)
- Copy results from `SHOW RESULTS` to a file
- Wait for a bit (users might want to see their final votes in `Show my votes`)
- `Delete data`

### Admin site

The below table describes available models. More detailed description of some of them are further down.

|model|description|
|-----------------------|-----------|
|Users     |Contains data about user accounts|
|Categories     |Contains the list of categories subject to voting. It's very important to not change any of the categories. There are parts of code that depend on this structure being the way it is. Currently, adding new categories or changing their names is impossible without introducing changes in code.           |
|Category Shows     |It represents a relation between Category and Show      |
|Characters     |Contains data about characters           |
|Full results|Contains data about results from previous editions of Fedi Anime Awards                                         |
|History results|Contains data about user votes from previous editions of Fedi Anime Awards                                                                                                                    |
|Import states     |Always holds only a single import state of the last executed import            |
|Music     |Contains data about music performances         |
|Nomination choices     |Contains user votes in nominations phase           |
|Nomination sets     |Contains user votes in final phase           |
|People     |Contains data about voice performances           |
|Shows     |Contains data about all nominated shows           |
|User history          |Contains data about user votes from previous editions of Fedi Anime Awards                                                  |
|Voting configs     |Contains the configuration data that determines some of the functionality of the website           |
|Task Results     |Contains detailed data about task performed in the background (currently just the imports)           |

### Initial data explained

Initially, the database contains only predefined information regarding `Categories`, and a default configuration.

The `Categories` must not be altered, as doing so will disrupt the application's functionality.

The configuration consists of four values: `current year`, `voting enabled`, `finals enabled`, and `signups enabled`.

`current year` – determines which year is displayed in various parts of the website (e.g., in titles) and serves as the reference date for calculating the age of user accounts registering on the platform.
The application assumes that the voting takes place in the year following the year for which the voting is held. For instance, if the voting is for the year 2025, only users whose Fediverse accounts were created before January 1, 2026, will be permitted to participate. If an account's age cannot be determined, the user is not granted voting access (registration of their account will fail). The default value initially set here (1000) effectively prevents users from registering accounts. No manual adjustment of this value is required, as `current year` is updated later during the data import process from AniList (unless you want to let users create accounts before everything is set up).

`voting enabled` – this value controls whether users are permitted to cast votes. Upon the initial launch of the application, voting is disabled (`voting enabled = False`), allowing for preliminary administrative tasks to be completed. Voting can be enabled or disabled at any time by modifying this value. More on this later.

`finals enabled` – this value determines the application's current operating mode. `False` indicates that the process is in the nomination phase, while `True` indicates the finals phase. More on this later.

`signups enabled` – this value controls whether sign-ups are enabled. Set to `False` prevents users from creating new accounts. It's `False` by default.

### Polls admin page layout

The first step for an administrator is to navigate to the **Polls** application admin page by clicking on the `POLLS` table header (`/admin/polls/`). At the top of this page, you will find the status of the most recent import. Below it, we have:
- `SHOW RESULTS` link to a page with current voting results (calculated when you open this page).
- `Results from previous editions` link that lets you view results from previous editions (also accessible for guest users on the home page – `View results` button)
- `POLLS` table where you can view and manipulate anime and vote data
- Controls for importing data from AniList and AnimeThemes:
  - `Choose a year` dropdown with `Populate the database` button – only visible when `Shows` table is empty. Used to import all the data from AniList and AnimeThemes for chosen year.
  - `AniList ID` field and `Add anime` button – you input ID of a show you want to import to the database. It's only visible when there's at least one entry in `Shows` table.
- `Delete data` button – deletes all anime data and user votes from the database. This is the last thing you do during the whole voting process. In order to preserve the votes after finishing the poll, you need to use `Save results & finish` button before (about that later). 
- `Switch to finals` switches the application's operating mode from the nomination phase to the final voting phase (sets `finals enabled` to `True`). It sets `voting enabled` to `False` and identifies and marks the finalists in each category.
- `Save nomination results` - after finishing the nomination phase, you click this button to permanently save the nomination results. Check if you need to ban someone at this point before doing that, because votes from users marked 'inactive' don't count.
- `Save final results & finish` button – sets `voting enabled` and `signups enabled` to `False` and saves current user final votes permanently as historical results (results from previous editions). It's only visible during finals, and this is the last action you perform before deleting the data. Copy and save current results from `SHOW RESULTS` in a file somewhere after doing this. It's more convenient that way (current results can be exported as Markdown formatted text).

### Voting preparations

Begin by importing data from AniList: select the year for which you are organizing the vote from the dropdown menu, then click the `Populate the database` button. This process runs as a background task and takes approximately 5-10 minutes. There is no automated notification system to alert you when the task is complete; you must refresh the page to check its status, which is displayed in the `Data import status` section on the same page. You perform this import only once, on an empty database. The button will cease to be visible when there are any entries in `Shows`.

The AniList data import process works as follows:
- For each season, the system retrieves data for the 80 top-rated shows (based on average score), excluding hentai and productions with country of origin other than Japan.
- For each show, it fetches data for the 30 most popular characters (based on the number of "favorites") and all associated songs from AnimeThemes.
- For each character, it retrieves information about their Japanese and English voice actors.
- During the import, the year you selected is automatically saved to the `current year` column in the `Voting configs`.

Importing from AniList automatically assigns a show to a category based on the genres it has on AniList.
|AniList genre| Category in the app|
|-------------|--------------------|
|Action| Action|
|Adventure| Fantasy/Adventure|
|Comedy| Comedy|
|Drama| Drama|
|Fantasy| Fantasy/Adventure|
|Mystery| Drama|
|Psychological| Drama|
|Romance| Romance|
|Sci-Fi| Fantasy/Adventure|
|Slice of Life| Slice of Life|

Additionally, series are added to "Anime of the Year" and "Animation" categories, movies to "Movie of the Year", and every show to "Soundtrack" (it is easier to manually remove excess entries later than to add everything to an empty category).

If you wish to remove an item from the database, you should start by deleting the show itself; deleting a show automatically removes all associated data, such as characters, voice performance (People), and musical sequence (Music), so it saves you a lot of work.

After a successful import, certain shows that have been imported from AniList should be completely removed from the database:
- series that begin in a given year but continue into the next (e.g., a series consisting of two consecutive cours that starts in the autumn and continues through the winter)
- chibi-shorts
- films that have premiered but are not globally available
- compilation films ???

The database may still have gaps. All donghua simply gets omitted, and because of how the query to AniList is structured, a series that began in the previous year but continued into the year for which the voting is being organized will not be imported automatically. Such series must be added manually.
To do this, use the `Add anime` button. Enter the AniList ID of the missing entry into the input field, and click that button. All associated information – characters, voice performances, and music performances – will then be imported.

If you do not wish to remove an entire show, but rather just remove it from a specific category, locate the relevant relationship in the `Category Show` table and delete it. Similarly, if you wish to add a show to a category, create a new entry in `Category Show` and assign the appropriate category and show to it.

Next, in the `Music` section, look for entries that lack a value in the `URL` column (you can change the sort order by clicking on the column header). "Insert songs" usually do not have an associated video on AnimeThemes, so you will need to manually add links from YouTube or another platform that allows public access to the song.

That covers all the necessary preparations for the voting process. Once this is done, you can enable voting by changing the `voting enabled` value in the `Voting configs`. By default `signups enabled` is also set to `False`, so you might have to change that as well, to allow users to create new accounts.

From this point on, users can cast their votes during the nomination phase.

### Voting process (nominations)

Throughout the voting period, you can monitor its progress by clicking the `SHOW RESULTS` link. The results are always up-to-date, as they are recalculated every time an administrator opens that page.

Should any issues arise, you can suspend the voting process at any time by changing the `voting enabled` value in `Voting configs`.

**If you encounter a problematic user, do not delete their account!**
While deleting the account would remove their votes, it would also allow the user to re-register using the same account name.
Instead, mark such a user as "inactive". This prevents them from re-registering or using their existing account. Their votes remain in the database but are excluded from the results' calculation.

It is possible that, during the finals, you might need to ban a user who participated in the nomination phase – a user whose votes influenced the already finalized nomination results. Since results are calculated in real-time, removing such a user would alter the nomination outcomes. The simplest solution is to save the nomination results to a file once the nomination phase concludes (copy them using `Nominations` button on page with the results, and save to a file), and then use that saved data whenever necessary (which should happen anyway, as you usually publish the nomination results before starting the finals). 

To transition from the nomination phase to the final phase, use the `Switch to Finals` button.

`Switch to Finals` button triggers the following changes:
- Voting is suspended (`voting enabled` is set to `False` in the `Voting configs`).
- The voting system switches to "finals" mode (`finals enabled` is set to `True` in the `Voting configs`).
- The application aggregates the results and identifies the 6 entries with the highest number of votes in each category. Each of these entries is assigned a `finalist` flag in the database (characters, people, music, and within the `Category Shows` section for shows).
- If there is a tie for the sixth position in a given category, more than 6 nominees may advance to the finals. If you prefer to limit the finals to exactly 6 entries despite a tie, you can manually disable the `finalist` flag for specific nominees.

`Switch to finals` button can be used multiple times if needed, because every time you use it, the current `finalist` flag of every entry in the database is reset to `False`, and only after that the results are recalculated.

After that is done, save the nomination results permanently too, using `Save nomination results` button.

### Voting preparations (finals)

Before re-enabling voting, you must manually download images for the finalists in the "Characters," "Musical sequence," and "Voice performance" categories and attach them to the corresponding database models. For the "Voice performance" category (People), you should add illustrations to the characters (in the "Characters" section) that are associated with a specific voice performance. This is because the voting is held for a performance in a particular role, rather than for the actor themselves, so in that section we display character pictures instead photos of actors. The need to manually download images for these categories arises because the way the lists for these categories are displayed changes during the finals, becoming consistent with the layout used for other categories. Furthermore, the images for these entries were not retrieved during the data import from AniList (due to the large number of items making it impractical).

Even when voting is disabled, an administrator can still view the current state of the categories. Disabling voting only affects the accounts of regular users.

After manually adding images, you can restart the voting process by changing the `voting enabled` value to `True` in the `Voting configs`.

To permanently end the voting, click `Save final results & finish` button. After that copy the results from the `SHOW RESULTS` section (copy to Markdown, save manually in a file).

### Cleanup

Before you start cleaning up, consider leaving the data in place for some period of time, because that data is used to calculate results in `Show my votes`. Users might want to access that section after the voting concludes to see their results and copy them as Markdown to share it on Lemmy. 

After that, you can delete the data that was needed to conduct the voting for chosen year without removing users or their historical data.

**It's important to save results with** `Save final results & finish` **button before this step** (and `Save nomination results` before that - you should have done that right after the nominations).

If you've done that, and you verified that results have been saved correctly (`Results from previous editions` link - you should see the aggregated results there; `History` button in user account - you should see your own votes from current year there), you can use `Delete data` button.
