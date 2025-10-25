# Daily Prayer with Encouraging Scripture 🙏

A simple Python tool to pray for your friend daily with encouraging Bible verses.

## Features

- **30+ Encouraging Bible Verses**: Carefully selected scriptures focused on hope, strength, peace, and God's promises
- **Daily Consistency**: Uses the date as a seed, so you'll see the same verse throughout the day
- **Personalized Prayers**: Customize with your friend's name
- **Beautiful Formatting**: Clean, readable prayer format

## How to Use

### Method 1: Interactive Mode
Simply run the script and follow the prompts:

```bash
python3 daily_prayer.py
```

You'll be asked to enter your friend's name, and the script will generate a personalized prayer.

### Method 2: Command Line with Friend's Name
Pass your friend's name as a command-line argument:

```bash
python3 daily_prayer.py "Sarah"
python3 daily_prayer.py "John Smith"
```

### Method 3: Quick Daily Prayer
For a quick daily prayer without prompts:

```bash
python3 daily_prayer.py "my friend"
```

## Example Output

```
╔══════════════════════════════════════════════════════════════╗
║                     DAILY PRAYER                             ║
║                    October 25, 2025                          ║
╚══════════════════════════════════════════════════════════════╝

📖 TODAY'S SCRIPTURE: Jeremiah 29:11

"For I know the plans I have for you, declares the Lord, plans to 
prosper you and not to harm you, plans to give you hope and a future."

🙏 PRAYER FOR SARAH:

Heavenly Father,

I come before You today lifting up Sarah in prayer...
```

## Setting Up Daily Reminders

### On Linux/Mac (using cron)
To run this prayer automatically every day, add to your crontab:

```bash
# Edit crontab
crontab -e

# Add this line to run at 8 AM daily
0 8 * * * cd /workspace && python3 daily_prayer.py "my friend" >> prayer_log.txt
```

### On Windows (using Task Scheduler)
1. Open Task Scheduler
2. Create a new task
3. Set trigger to daily at your preferred time
4. Set action to run: `python daily_prayer.py "friend's name"`

## Customization

You can easily customize the script:

1. **Add More Verses**: Edit the `ENCOURAGING_SCRIPTURES` list in the script
2. **Modify Prayer Template**: Edit the `generate_prayer()` function
3. **Change Formatting**: Adjust the prayer format in the template string

## Included Bible Verses

The script includes 30 encouraging scriptures from various books including:
- Psalms (comfort and strength)
- Proverbs (wisdom)
- Isaiah (hope and promises)
- Philippians (joy and peace)
- Romans (assurance)
- And many more!

## Tips for Meaningful Prayer

1. **Be Consistent**: Try to pray at the same time each day
2. **Be Specific**: Add specific prayer requests for your friend
3. **Follow Up**: Share the scripture with your friend
4. **Journal**: Keep track of prayers and answered prayers
5. **Pray Together**: Consider praying with your friend

## Scripture References

All verses are from the New International Version (NIV) of the Bible.

## License

This tool is provided freely for personal use in encouraging others and growing in faith.

---

*"Pray continually." - 1 Thessalonians 5:17*

*"The prayer of a righteous person is powerful and effective." - James 5:16*
