#!/usr/bin/env python3
"""
Daily Prayer with Encouraging Scripture
A tool to generate daily prayers for a friend with Bible verses
"""

import random
from datetime import datetime

# Collection of encouraging Bible verses
ENCOURAGING_SCRIPTURES = [
    {
        "verse": "For I know the plans I have for you, declares the Lord, plans to prosper you and not to harm you, plans to give you hope and a future.",
        "reference": "Jeremiah 29:11"
    },
    {
        "verse": "The Lord is my strength and my shield; my heart trusts in him, and he helps me. My heart leaps for joy, and with my song I praise him.",
        "reference": "Psalm 28:7"
    },
    {
        "verse": "Cast all your anxiety on him because he cares for you.",
        "reference": "1 Peter 5:7"
    },
    {
        "verse": "The Lord is close to the brokenhearted and saves those who are crushed in spirit.",
        "reference": "Psalm 34:18"
    },
    {
        "verse": "Do not be anxious about anything, but in every situation, by prayer and petition, with thanksgiving, present your requests to God.",
        "reference": "Philippians 4:6"
    },
    {
        "verse": "The Lord himself goes before you and will be with you; he will never leave you nor forsake you. Do not be afraid; do not be discouraged.",
        "reference": "Deuteronomy 31:8"
    },
    {
        "verse": "I can do all this through him who gives me strength.",
        "reference": "Philippians 4:13"
    },
    {
        "verse": "But those who hope in the Lord will renew their strength. They will soar on wings like eagles; they will run and not grow weary, they will walk and not be faint.",
        "reference": "Isaiah 40:31"
    },
    {
        "verse": "Trust in the Lord with all your heart and lean not on your own understanding; in all your ways submit to him, and he will make your paths straight.",
        "reference": "Proverbs 3:5-6"
    },
    {
        "verse": "Come to me, all you who are weary and burdened, and I will give you rest.",
        "reference": "Matthew 11:28"
    },
    {
        "verse": "The Lord is my shepherd, I lack nothing. He makes me lie down in green pastures, he leads me beside quiet waters, he refreshes my soul.",
        "reference": "Psalm 23:1-3"
    },
    {
        "verse": "And we know that in all things God works for the good of those who love him, who have been called according to his purpose.",
        "reference": "Romans 8:28"
    },
    {
        "verse": "The Lord bless you and keep you; the Lord make his face shine on you and be gracious to you; the Lord turn his face toward you and give you peace.",
        "reference": "Numbers 6:24-26"
    },
    {
        "verse": "Be strong and courageous. Do not be afraid or terrified because of them, for the Lord your God goes with you; he will never leave you nor forsake you.",
        "reference": "Deuteronomy 31:6"
    },
    {
        "verse": "Peace I leave with you; my peace I give you. I do not give to you as the world gives. Do not let your hearts be troubled and do not be afraid.",
        "reference": "John 14:27"
    },
    {
        "verse": "The Lord is gracious and compassionate, slow to anger and rich in love.",
        "reference": "Psalm 145:8"
    },
    {
        "verse": "Have I not commanded you? Be strong and courageous. Do not be afraid; do not be discouraged, for the Lord your God will be with you wherever you go.",
        "reference": "Joshua 1:9"
    },
    {
        "verse": "The Lord is my light and my salvation—whom shall I fear? The Lord is the stronghold of my life—of whom shall I be afraid?",
        "reference": "Psalm 27:1"
    },
    {
        "verse": "God is our refuge and strength, an ever-present help in trouble.",
        "reference": "Psalm 46:1"
    },
    {
        "verse": "But the fruit of the Spirit is love, joy, peace, forbearance, kindness, goodness, faithfulness, gentleness and self-control.",
        "reference": "Galatians 5:22-23"
    },
    {
        "verse": "May the God of hope fill you with all joy and peace as you trust in him, so that you may overflow with hope by the power of the Holy Spirit.",
        "reference": "Romans 15:13"
    },
    {
        "verse": "He heals the brokenhearted and binds up their wounds.",
        "reference": "Psalm 147:3"
    },
    {
        "verse": "The Lord your God is with you, the Mighty Warrior who saves. He will take great delight in you; in his love he will no longer rebuke you, but will rejoice over you with singing.",
        "reference": "Zephaniah 3:17"
    },
    {
        "verse": "Therefore do not worry about tomorrow, for tomorrow will worry about itself. Each day has enough trouble of its own.",
        "reference": "Matthew 6:34"
    },
    {
        "verse": "So do not fear, for I am with you; do not be dismayed, for I am your God. I will strengthen you and help you; I will uphold you with my righteous right hand.",
        "reference": "Isaiah 41:10"
    },
    {
        "verse": "Rejoice in the Lord always. I will say it again: Rejoice!",
        "reference": "Philippians 4:4"
    },
    {
        "verse": "The Lord will fight for you; you need only to be still.",
        "reference": "Exodus 14:14"
    },
    {
        "verse": "Let us not become weary in doing good, for at the proper time we will reap a harvest if we do not give up.",
        "reference": "Galatians 6:9"
    },
    {
        "verse": "When you pass through the waters, I will be with you; and when you pass through the rivers, they will not sweep over you.",
        "reference": "Isaiah 43:2"
    },
    {
        "verse": "The Lord will guide you always; he will satisfy your needs in a sun-scorched land and will strengthen your frame.",
        "reference": "Isaiah 58:11"
    }
]


def get_daily_scripture(seed=None):
    """
    Get a scripture for the day. Uses date as seed for consistency within a day.
    
    Args:
        seed: Optional seed for random selection. Defaults to current date.
    
    Returns:
        dict: Scripture with 'verse' and 'reference' keys
    """
    if seed is None:
        # Use current date as seed so same verse appears all day
        today = datetime.now().strftime("%Y-%m-%d")
        seed = hash(today)
    
    random.seed(seed)
    return random.choice(ENCOURAGING_SCRIPTURES)


def generate_prayer(friend_name="my friend"):
    """
    Generate a prayer for a friend with today's scripture.
    
    Args:
        friend_name: Name of the friend to pray for
    
    Returns:
        str: Complete prayer with scripture
    """
    scripture = get_daily_scripture()
    
    today = datetime.now().strftime("%B %d, %Y")
    
    prayer = f"""
╔══════════════════════════════════════════════════════════════╗
║                     DAILY PRAYER                             ║
║                    {today:^38}                    ║
╚══════════════════════════════════════════════════════════════╝

📖 TODAY'S SCRIPTURE: {scripture['reference']}

"{scripture['verse']}"

🙏 PRAYER FOR {friend_name.upper()}:

Heavenly Father,

I come before You today lifting up {friend_name} in prayer. Thank You 
for the gift of this friendship and for Your faithful presence in both 
of our lives.

Lord, I pray that You would encourage {friend_name}'s heart today. As 
Your Word reminds us in {scripture['reference']}, may {friend_name} 
hold onto this promise and find strength, hope, and peace in You.

Father, I ask that You:
  • Grant {friend_name} Your wisdom and guidance in every decision
  • Provide comfort and peace in times of uncertainty or struggle
  • Surround {friend_name} with Your love and protection
  • Strengthen their faith and draw them closer to You
  • Fill their heart with joy and their mind with Your peace
  • Help them see Your hand at work in their life

Lord, whatever challenges or joys this day brings, may {friend_name} 
feel Your presence and know that You are always near. Give them courage 
to face difficulties and gratitude to celebrate blessings.

I pray all this in the precious name of Jesus Christ.

Amen.

══════════════════════════════════════════════════════════════════

💝 Remember: You are loved, you are valued, and you are never alone.
   God is with you always!

══════════════════════════════════════════════════════════════════
"""
    
    return prayer


def main():
    """Main function to display daily prayer"""
    import sys
    
    print("\n" + "="*70)
    print("  WELCOME TO DAILY PRAYER WITH ENCOURAGING SCRIPTURE")
    print("="*70 + "\n")
    
    # Check for command line arguments
    if len(sys.argv) > 1:
        friend_name = " ".join(sys.argv[1:])
    else:
        try:
            friend_name = input("Enter your friend's name (or press Enter for 'my friend'): ").strip()
        except EOFError:
            friend_name = ""
        
        if not friend_name:
            friend_name = "my friend"
    
    prayer = generate_prayer(friend_name)
    print(prayer)
    
    # Option to see more scriptures (skip if non-interactive)
    if sys.stdin.isatty():
        print("\n" + "="*70)
        try:
            show_more = input("\nWould you like to see more encouraging scriptures? (yes/no): ").strip().lower()
            
            if show_more in ['yes', 'y']:
                print("\n📖 MORE ENCOURAGING SCRIPTURES:\n")
                for i, scripture in enumerate(ENCOURAGING_SCRIPTURES[:10], 1):
                    print(f"{i}. {scripture['reference']}")
                    print(f"   \"{scripture['verse']}\"\n")
        except EOFError:
            pass


if __name__ == "__main__":
    main()
