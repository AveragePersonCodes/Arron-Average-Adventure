# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define m = Character("Mira", colors="#E6E6FA")
define a = Character("Aaron", colors="#00FF00")
define at = Character("Internal Thoughts", colors="#98FB98")
define l = Character("Leon")
define wh = Character("???")

image bg black= "Black.png"
image mira reg= "Mira reg.png"
image mira regt= "Mira reg talking.png"
image mira shyt= "Mira shy talking.png"
image mira shy= "Mira shy.png"
image mira shocked= "Mira shocked.png"
image mira shockedt= "Mira shocked talking.png"
image mira full body= "Mira wholebody.png"
image mira yandere= "Mira yandere.png"
image mira yanderet= "Mira yandere talking.png"

image lisa fully body= "Lisa whole body.png"
image lisa det= "Lisa determined.png"
image lisa dett= "Lisa determined talking.png"
image lisa insp= "Lisa inspired.png"
image lisa inspt= "Lisa Inspired talking.png"
image lisa nt= "Lisa neutral.png"
image lisa ntt= "Lisa neutral talking.png"
image lisa shocked= "Lisa shocked.png"
image lisa greet= "Lisa Greeting.png"

image classroom= "Classroom.png"

image park = "Fall park.png"
define building = "School building.png"
define streets = "Streets.png"
image basement = "Basement.png"


# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    show scene park:
      "Fall park.png"
      zoom.70

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show mira reg:
      "mira reg.png"
      zoom 0.5


    # These display lines of dialogue.

    at "I can't belive it had been over year since I had been friends with Mira.  It felt like it was just yesterday when we had met but at the same time known eachother for years."

    at "Ah right it was around this time fo year when we had first met."
    scene park:
      "Fall park.png"
      zoom.40
    a "Man I feel like there is someone wanting to talk to me but I can't put my finger on it"
    show mira whole body:
      "Mira wholebody.png"
      zoom.30
      xpos 0.3
      ypos .5

    a "Who is that girl and why is she walking towards me"


    show mira shyt with dissolve:
      "Mira shy talking.png"
      zoom 0.5
      xpos 0
      ypos 0
    m "E-e-e-excuse me, my name i-i-i-is Mira and I would like to b-b-be friends with you."
    show mira shy with dissolve:
      zoom 0.5
    at "She seems like she is on the brink of breaking down and I have no reason to say no to the poor girl"

    a "Sure I see no problem"
    show mira shocked with dissolve:
      zoom 0.5
    a "Are you ok, Mira was it?"

    show mira shockedt with dissolve:
      zoom 0.5
    m "R-r-r-really?  Y-y-y-you're not lying right? No taksies backsies!"
    hide mira with dissolve
    m "What a strange girl oh well I hope I made a decent impression"
    
    show mira regt with dissolve:
      zoom 0.5 
    m "Aaron.  Aaron.  AAron!!"

    m "Hey I see that stupid smirk on your face what is it now."
    show mira reg with dissolve:
      zoom 0.5
    a "Ah its nothing it was nothing I was just reminiscing about the past"
    show mira shocked with dissolve:
      zoom 0.5 
    at "Ah right I forgot about this"
    show mira shyt with dissolve:
      zoom 0.5
    m "Don't you dare think about it again.  AAAhhh, why must you think about it"
    a "Its around this time we first met right.  I just can't help it"
    show mira reg with dissolve:
      zoom 0.5
    at "huh I expected her to be in distress for longer"
    show mira regt with dissolve
    m "I guess your right.  It has been that long huh.  Well it is true that time flies but we are about to be late for school so lets start running."
    hide mira with dissolve

    at "Ah piss its hopefully there isn't much people for the morning rush" 
    a "Hey wait for me Mira!!"
    m "From the distance.  As if hurry up you slowpoke"
    hide park

label sprites:
    show image building:
      "School building.png"
      xpos -0.3
      ypos -0.7
              
    show mira whole body:
      "Mira wholebody.png"
      zoom .30
      xpos 0.2
      ypos 0
    m "Hah hah.  Looks like we made it on time with plenty of time to spare too."
    a "Hah, hah, hah, yeah turns we got here much faster than expected" 
    show mira regt with dissolve:
      zoom 0.5 
    m "We got some time to kill until then but we have nothing really goi-"
    wh "AAAAARRRROOOOONNN!!!"
    show mira shocked with dissolve:
      zoom 0.5
    a "Who could that be"
    show mira regt with dissolve:
      zoom 0.5
    m "I have no clue?"
    show mira reg:
      zoom 0.5
    show lisa greet with dissolve:
      "lisa Greeting.png"
      zoom 0.5
      zoom .30
      xpos -0.2
      ypos 0.4
    a "I think I know whos after me"
    show lisa insp with dissolve:
      "lisa inspired talking.png"
      zoom 0.5
      xpos -0.2
      ypos 0


    wh "Man Aaron are you down for me to stay at your place.  I was so sore after we spent our time together at our destination"
    show lisa insp with dissolve:
      zoom 0.5
    show mira regt with dissolve:
      zoom 0.5
    m "You're disgusting Aaron."
    show mira reg with dissolve:
      zoom 0.5

    a "SERIOUSLY STOP SAYING SUCH SUGGESTIVE WORDS IN PUBLIC!!!  I'm telling you Mira it is not what you think it is."
    show lisa inspt with dissolve:
      zoom 0.5
    
    wh "What do you mean our time together was all for naught even giving you my first time"
    show lisa insp with dissolve:
      zoom 0.5
    a "AGAiN STOP WITH THE WORDING"
    show mira regt with dissolve:
      zoom 0.5
    m "Sooo? whos this girl if your not elaborating with your ~alone time~ with her"
    show mira reg with dissolve:
      zoom 0.5
    a "I am telling Mira it is not what you are thinking in your head in this point and time."
    show mira regt with dissolve:
      zoom 0.5
    m "So you're planning to do it with her huh?"
    show mira reg with dissolve:
      zoom 0.5
    show lisa inspt with dissolve:
      zoom 0.5
    wh "You dirty dog you if you wanted to you always have my permission"
    show lisa insp with dissolve:
      zoom 0.5
    a "NO!! NO!! NO!! I never plan to do anything to him in any sort of way.  And just so you know the first time he brought up was just a hug"
    show mira shyt with dissolve:
      zoom 0.5
    m "Wait you said him, like a dude"
    show lisa ntt with dissolve:
      zoom 0.5
    show mira shocked with dissolve:
      zoom 0.5
    wh "Yep I'm a dude through and through"
    show lisa nt with dissolve:
      zoom 0.5
    a "Yeah he's my childhood friend Leon and he's always like this since we were little.  He always make such innuendos in public constantly that I have to plea to him not to do it"
    show lisa inspt with dissolve:
      zoom 0.5
    l "Keep on dreaming you're never escaping me"
    show lisa nt with dissolve:
      zoom 0.5
    show mira regt with dissolve:
      zoom 0.5
    m "The bell wrung we better catch our classes before we miss out on anything"
    show mira reg with dissolve:
      zoom 0.5
    show lisa ntt with dissolve:
      zoom 0.5
    l "Hey you can go Aaron I have to talk to Mira here about something.  We can catch up later"
    show lisa insp with dissolve:
      zoom 0.5
    a "Alright fine well cya guys"
    hide lisa with dissolve
    hide mira with dissolve
    hide image building
label class:
    show scene classroom with dissolve:
      "Classroom.png"
      zoom 0.4
      xpos 0
      ypos -0.1
    at "Man why did Leon had to do that in front of the school.  I just can't with him, I mean how long since I know the guy what 10 years and he still doesn't answer my pleas."
    at "Ugh, and that face.  I know what that face means, hopefully he goes easy on her unlike me"
    at "Welp I might as well finish the day and meet up with them"
    hide classroom
label outside:
    show image streets with dissolve:
      "Streets.png"
      zoom 0.7
      xpos -0.4
      ypos 0
    at "Well I'll be damned that took longer than expected.  I mean they can't be out now at this time so might as well return home"
    show mira yandere with dissolve:
      zoom 0.5
    a "JESUS!!! ... Mira you scared me what are you doing"
    show mira yanderet with dissolve:
      zoom 0.5
    m "Aaron how could you lie to me"
    show mira yandere with dissolve:
      zoom 0.5

    a "Mira you're scaring me what do you mean when I lied to you" 
    show mira yanderet with dissolve:
      zoom 0.5
    m "You had other women talking to you besides me for years.  But I would forgive you if you tell me the woman you've been with"
    show mira yandere with dissolve:
      zoom 0.5
    a "What are you talking about I only know guys and you so there can't be any other women"
    show mira yanderet with dissolve:
      zoom 0.5
    m "LIES, YOU'VE BEEN WITH THAT WHORE OF A PERSON LISA"
    show mira yandere with dissolve:
      zoom 0.5
    a "I know no Lisa the only person that have an L in their name is Leon"
    show mira yanderet with dissolve:
      zoom 0.8
      
    m "HER THATS THE WHORE I'M TALKING ABOUT DID YOU SERIOUSLY NOT NOTICE THAT LEON WAS JUST LISA.  SHE WAS SUCH SUGGESTIONS TO YOU THAT I BET YOU HAD TAKEN UP ON ONE OF THEM."
    a "Mira calm down I'm telling you I didn't knew about Leon being a girl named Lisa"
    m "NO YOU CALM DOWN I WILL HANDLE IT MYSELF"
    hide mira

label basement:
    show bg black:
      "Black.png"
      zoom 1
      xpos 0
      ypos 0
    a "Ow my head hurts."
    a "Hello."
    a "Can someone hear me."  
    a "HELLO!!!"  
    a "SOMEONE HELP ME!!!"
    at "Where am I.  Why is it so dark.  I was last with Mira before I was here."
    show basement:
      "basement.png"
      zoom 0.7
      xpos 0
      ypos 0
    show mira yanderet with dissolve:
      zoom 0.7
    m "Hello there my love.  I am so sorry for not coming here as soon as you woke up and I know that this sucks but this is all for the better.  I could never ever stop loving you.  I have been taking care after you for a while and that BITCH Lisa always got in our way"
    m "But no more can she get in our way of our eternal and boundless love my dear.  Now let me take care of you forever and ever until death do us part"
    show mira full body with dissolve:
      zoom 0.3

    a "Mira wait don't go you can't do this to me."
    m "Oh but I can take good care of yourself dear"

    m "Take care my love"
    hide mira with dissolve
    a "NO WAIT STOP IT, I DON'T WANT TO BE HERE PLEASE"
    m "This is for our love Aaron love you bye"

    # This ends the game.

    return
