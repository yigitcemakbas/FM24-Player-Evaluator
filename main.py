from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()

api_key=os.getenv("OPENAI_API_KEY")
if api_key is None:
    raise ValueError("OPENAI_API_KEY not found in environment variables.")

client=OpenAI(api_key=api_key)

def clear_screen():
    os.system('cls' if os.name=='nt' else 'clear')

def attributes():
    player_attributes={}

    attribute_list=[
        #TECHNICAL
        "Corners", "Crossing", "Dribbling","Finishing","First Touch",
        "Free Kick Taking", "Heading", "Long Shots","Marking","Passing",
        "Penalty Taking","Tackling","Technique",
        #MENTAL
        "Aggression","Anticipation","Bravery","Composure","Concentration",
        "Decisions","Determination","Flair","Off The Ball","Positioning",
        "Teamwork","Vision","Work Rate",
        #PHYSICAL
        "Acceleration","Agility","Balance","Jumping Reach","Pace","Stamina",
        "Strength"
    ]
    for name in attribute_list:
        while True:
            value=input(f"{name}: ")
            if value.isnumeric():
                player_attributes[name]=int(value)
                break
            else:
                print("Invalid input. Enter a number.")
        
    return player_attributes

def fb(player_attributes):
    #---FULLBACKS---#
    fb_technical_weight=(
    0.0*player_attributes["Corners"]
    +0.15*player_attributes["Crossing"]
    +0.1*player_attributes["Dribbling"]
    +0.0*player_attributes["Finishing"]
    +0.1*player_attributes["First Touch"]
    +0.0*player_attributes["Free Kick Taking"]
    +0.0*player_attributes["Heading"]
    +0.0*player_attributes["Long Shots"]
    +0.2*player_attributes["Marking"]
    +0.1*player_attributes["Passing"]
    +0.0*player_attributes["Penalty Taking"]
    +0.2*player_attributes["Tackling"]
    +0.15*player_attributes["Technique"]
    )

    fb_mental_weight=(
    0.0*player_attributes["Aggression"]
    +0.2*player_attributes["Anticipation"]
    +0.0*player_attributes["Bravery"]
    +0.0*player_attributes["Composure"]
    +0.1*player_attributes["Concentration"]
    +0.1*player_attributes["Decisions"]
    +0.0*player_attributes["Determination"]
    +0.0*player_attributes["Flair"]
    +0.1*player_attributes["Off The Ball"]
    +0.20*player_attributes["Positioning"]
    +0.0*player_attributes["Vision"]
    +0.3*player_attributes["Work Rate"]
    )
    
    fb_physical_weight=(
    0.4*player_attributes["Acceleration"]
    +0.1*player_attributes["Agility"]
    +0.05*player_attributes["Balance"]
    +0.0*player_attributes["Jumping Reach"]
    +0.35*player_attributes["Pace"]
    +0.1*player_attributes["Stamina"]
    +0.0*player_attributes["Strength"]
    )

    fb_bonus_weights={
        "Long Shots":0.1,
        "Finishing":0.07,
        "Vision":0.4,
        "Flair":0.2,
        "Jumping Reach":0.1,
        "Heading":0.1,
        "Penalty Taking":0.09,
        "Bravery":0.12,
        "Strength":0.1,
        "Teamwork":0.1
    }
    fb_actual_bonus=sum(player_attributes[attr]*weight for attr,weight in fb_bonus_weights.items())       
    fb_bonus_weights_sum=sum(fb_bonus_weights.values())
    fb_normalized_bonus=sum(player_attributes[attr]*weight for attr, weight in fb_bonus_weights.items())/fb_bonus_weights_sum

    fb_bonus_max=20*fb_bonus_weights_sum
    technical_max=260
    mental_max=240
    physical_max=140

    fb_sum_limit=technical_max+mental_max+physical_max+fb_bonus_max
    fb_sum=fb_technical_weight+fb_mental_weight+fb_physical_weight+fb_normalized_bonus

    player_rating=fb_sum/fb_sum_limit*100        
    return player_rating

def cb(player_attributes):
    #---CENTERBACKS---#
    cb_technical_weight=(
    0.0*player_attributes["Corners"]
    +0.0*player_attributes["Crossing"]
    +0.0*player_attributes["Dribbling"]
    +0.0*player_attributes["Finishing"]
    +0.1*player_attributes["First Touch"]
    +0.0*player_attributes["Free Kick Taking"]
    +0.21*player_attributes["Heading"]
    +0.0*player_attributes["Long Shots"]
    +0.22*player_attributes["Marking"]
    +0.0*player_attributes["Penalty Taking"]
    +0.1*player_attributes["Passing"]
    +0.3*player_attributes["Tackling"]
    +0.07*player_attributes["Technique"]
    )

    cb_mental_weight=(
    0.05*player_attributes["Aggression"]
    +0.15*player_attributes["Anticipation"]
    +0.15*player_attributes["Bravery"]
    +0.2*player_attributes["Composure"]
    +0.15*player_attributes["Concentration"]
    +0.0*player_attributes["Determination"]
    +0.0*player_attributes["Flair"]
    +0.0*player_attributes["Off The Ball"]
    +0.27*player_attributes["Positioning"]
    +0.015*player_attributes["Vision"]
    +0.015*player_attributes["Work Rate"]
    )
    
    cb_physical_weight=(
    0.01*player_attributes["Acceleration"]
    +0.01*player_attributes["Agility"]
    +0.01*player_attributes["Balance"]
    +0.27*player_attributes["Jumping Reach"]
    +0.4*player_attributes["Pace"]
    +0.0*player_attributes["Stamina"]
    +0.3*player_attributes["Strength"]
    )

    cb_bonus_weights={
        "Corners":0.06,
        "Dribbling":3.0,
        "Stamina":2.0,
        "Long Shots":0.1,
        "Finishing":0.1,
        "Flair":0.1,
        "Penalty Taking":0.1,
        "Determination":0.3,
        "Off The Ball":0.07,
        "Teamwork":0.15
    }
    cb_actual_bonus=sum(player_attributes[attr]*weight for attr,weight in cb_bonus_weights.items())       
    cb_bonus_weights_sum=sum(cb_bonus_weights.values())
    cb_normalized_bonus=sum(player_attributes[attr]*weight for attr, weight in cb_bonus_weights.items())/cb_bonus_weights_sum

    cb_bonus_max=20*cb_bonus_weights_sum
    technical_max=260
    mental_max=240
    physical_max=140

    cb_sum_limit=technical_max+mental_max+physical_max+cb_bonus_max
    cb_sum=cb_technical_weight+cb_mental_weight+cb_physical_weight+cb_normalized_bonus

    player_rating=cb_sum/cb_sum_limit*100        
    return player_rating

def cm(player_attributes):
    #---CENTRAL MIDFIELD---#

    cm_technical_weight=(
    0.0*player_attributes["Corners"]
    +0.0*player_attributes["Crossing"]
    +0.05*player_attributes["Dribbling"]
    +0.04*player_attributes["Finishing"]
    +0.06*player_attributes["First Touch"]
    +0.0*player_attributes["Free Kick Taking"]
    +0.0*player_attributes["Heading"]
    +0.07*player_attributes["Long Shots"]
    +0.13*player_attributes["Marking"]
    +0.15*player_attributes["Passing"]
    +0.0*player_attributes["Penalty Taking"]
    +0.25*player_attributes["Tackling"]
    +0.25*player_attributes["Technique"]
    )

    cm_mental_weight=(
    0.1*player_attributes["Aggression"]
    +0.15*player_attributes["Anticipation"]
    +0.05*player_attributes["Bravery"]
    +0.05*player_attributes["Composure"]
    +0.0*player_attributes["Concentration"]
    +0.1*player_attributes["Decisions"]
    +0.0*player_attributes["Determination"]
    +0.0*player_attributes["Flair"]
    +0.2*player_attributes["Off The Ball"]
    +0.1*player_attributes["Positioning"]
    +0.1*player_attributes["Vision"]
    +0.15*player_attributes["Work Rate"]
    )

    cm_physical_weight=(
    0.1*player_attributes["Acceleration"]
    +0.1*player_attributes["Agility"]
    +0.15*player_attributes["Balance"]
    +0.1*player_attributes["Jumping Reach"]
    +0.2*player_attributes["Pace"]
    +0.25*player_attributes["Stamina"]
    +0.1*player_attributes["Strength"]
    )

    cm_bonus_weights={
        "Corners": 0.1,
        "Crossing": 0.2,
        "Free Kick Taking": 0.4,
        "Heading":0.2,
        "Penalty Taking": 0.2,
        "Concentration":0.1,
        "Flair":0.1,
        "Determination":0.2,
        "Teamwork":0.3
    }
    cm_actual_bonus=sum(player_attributes[attr]*weight for attr,weight in cm_bonus_weights.items())       
    cm_bonus_weights_sum=sum(cm_bonus_weights.values())
    cm_normalized_bonus=sum(player_attributes[attr]*weight for attr, weight in cm_bonus_weights.items())/cm_bonus_weights_sum

    cm_bonus_max=20*cm_bonus_weights_sum
    technical_max=260
    mental_max=240
    physical_max=140

    cm_sum_limit=technical_max+mental_max+physical_max+cm_bonus_max
    cm_sum=cm_technical_weight+cm_mental_weight+cm_physical_weight+cm_normalized_bonus

    player_rating=cm_sum/cm_sum_limit*100        
    return player_rating

def cam(player_attributes):
    #---CENTRAL ATTACKING MIDFIELD---#
    
    cam_technical_weight=(
    0.03*player_attributes["Corners"]
    +0.05*player_attributes["Crossing"]
    +0.05*player_attributes["Dribbling"]
    +0.04*player_attributes["Finishing"]
    +0.14*player_attributes["First Touch"]
    +0.05*player_attributes["Free Kick Taking"]
    +0.0*player_attributes["Heading"]
    +0.05*player_attributes["Long Shots"]
    +0.06*player_attributes["Marking"]
    +0.27*player_attributes["Passing"]
    +0.0*player_attributes["Penalty Taking"]
    +0.01*player_attributes["Tackling"]
    +0.25*player_attributes["Technique"]
    )

    cam_mental_weight=(
    0.0*player_attributes["Aggression"]
    +0.05*player_attributes["Anticipation"]
    +0.0*player_attributes["Bravery"]
    +0.2*player_attributes["Composure"]
    +0.0*player_attributes["Concentration"]
    +0.2*player_attributes["Decisions"]
    +0.0*player_attributes["Determination"]
    +0.05*player_attributes["Flair"]
    +0.2*player_attributes["Off The Ball"]
    +0.3*player_attributes["Vision"]
    )

    cam_physical_weight=(
    0.25*player_attributes["Acceleration"]
    +0.275*player_attributes["Agility"]
    +0.15*player_attributes["Balance"]
    +0.0*player_attributes["Jumping Reach"]
    +0.175*player_attributes["Pace"]
    +0.0*player_attributes["Stamina"]
    +0.15*player_attributes["Strength"]
    )

    cam_bonus_weights={
        "Corners":0.4,
        "Crossing":0.3,
        "Heading":0.04,
        "Long Shots":0.3,
        "Free Kick Taking":0.4,
        "Penalty Taking": 0.4,
        "Aggression":0.3,
        "Bravery":0.15,
        "Determination":0.3,
        "Teamwork":0.6,
        "Stamina":0.3
    }
    cam_actual_bonus=sum(player_attributes[attr]*weight for attr,weight in cam_bonus_weights.items())       
    cam_bonus_weights_sum=sum(cam_bonus_weights.values())
    cam_normalized_bonus=sum(player_attributes[attr]*weight for attr, weight in cam_bonus_weights.items())/cam_bonus_weights_sum

    cam_bonus_max=20*cam_bonus_weights_sum
    technical_max=260
    mental_max=240
    physical_max=140

    cam_sum_limit=technical_max+mental_max+physical_max+cam_bonus_max
    cam_sum=cam_technical_weight+cam_mental_weight+cam_physical_weight+cam_normalized_bonus

    player_rating=cam_sum/cam_sum_limit*100        
    return player_rating

def winger(player_attributes):
    #---WINGER---#

    winger_technical_weight=(
    0.03*player_attributes["Corners"]
    +0.2*player_attributes["Crossing"]
    +0.3*player_attributes["Dribbling"]
    +0.1*player_attributes["Finishing"]
    +0.1*player_attributes["First Touch"]
    +0.0*player_attributes["Free Kick Taking"]
    +0.0*player_attributes["Heading"]
    +0.02*player_attributes["Long Shots"]
    +0.0*player_attributes["Marking"]
    +0.08*player_attributes["Passing"]
    +0.0*player_attributes["Penalty Taking"]
    +0.0*player_attributes["Tackling"]
    +0.17*player_attributes["Technique"]
    )

    winger_mental_weight=(
    0.0*player_attributes["Aggression"]
    +0.2*player_attributes["Anticipation"]
    +0.0*player_attributes["Bravery"]
    +0.05*player_attributes["Composure"]
    +0.1*player_attributes["Concentration"]
    +0.15*player_attributes["Decisions"]
    +0.0*player_attributes["Determination"]
    +0.15*player_attributes["Flair"]
    +0.15*player_attributes["Off The Ball"]
    +0.1*player_attributes["Vision"]
    +0.1*player_attributes["Work Rate"]
    )

    winger_physical_weight=(
    0.2*player_attributes["Acceleration"]
    +0.25*player_attributes["Agility"]
    +0.15*player_attributes["Balance"]
    +0.0*player_attributes["Jumping Reach"]
    +0.2*player_attributes["Pace"]
    +0.15*player_attributes["Stamina"]
    +0.05*player_attributes["Strength"]
    )

    winger_bonus_weights={
        "Corners": 0.4,
        "Heading": 0.07,
        "Free Kick Taking": 0.4,
        "Penalty Taking": 0.4,
        "Marking": 0.02,
        "Tackling":0.01
    }
    winger_actual_bonus=sum(player_attributes[attr]*weight for attr,weight in winger_bonus_weights.items())       
    winger_bonus_weights_sum=sum(winger_bonus_weights.values())
    winger_normalized_bonus=sum(player_attributes[attr]*weight for attr, weight in winger_bonus_weights.items())/winger_bonus_weights_sum

    winger_bonus_max=20*winger_bonus_weights_sum
    technical_max=260
    mental_max=240
    physical_max=140

    winger_sum_limit=technical_max+mental_max+physical_max+winger_bonus_max
    winger_sum=winger_technical_weight+winger_mental_weight+winger_physical_weight+winger_normalized_bonus

    player_rating=winger_sum/winger_sum_limit*100        
    return player_rating


def st(player_attributes):
    #---STRIKER---#
    st_technical_weight=(
        0.0*player_attributes["Corners"]
        +0.0*player_attributes["Crossing"]
        +0.03*player_attributes["Dribbling"]
        +0.5*player_attributes["Finishing"]
        +0.05*player_attributes["First Touch"]
        +0.0*player_attributes["Free Kick Taking"]
        +0.2*player_attributes["Heading"]
        +0.05*player_attributes["Long Shots"]
        +0.04*player_attributes["Passing"]
        +0.0*player_attributes["Penalty Taking"]
        +0.0*player_attributes["Tackling"]
        +0.13*player_attributes["Technique"]
    )

    st_mental_weight=(
        0.0*player_attributes["Aggression"]
        +0.2*player_attributes["Anticipation"]
        +0.1*player_attributes["Bravery"]
        +0.2*player_attributes["Composure"]
        +0.1*player_attributes["Concentration"]
        +0.1*player_attributes["Decisions"]
        +0.1*player_attributes["Determination"]
        +0.0*player_attributes["Flair"]
        +0.2*player_attributes["Off The Ball"]
        +0.0*player_attributes["Positioning"]
        +0.0*player_attributes["Vision"]
        +0.0*player_attributes["Work Rate"]
    )

    st_physical_weight=(
        0.2*player_attributes["Acceleration"]
        +0.1*player_attributes["Agility"]
        +0.1*player_attributes["Balance"]
        +0.3*player_attributes["Jumping Reach"]
        +0.15*player_attributes["Pace"]
        +0.05*player_attributes["Stamina"]
        +0.1*player_attributes["Strength"]
    )

    st_bonus_weights={
        "Corners": 0.4,
        "Heading": 0.07,
        "Free Kick Taking": 0.4,
        "Penalty Taking": 0.4,
        "Marking": 0.02,
        "Penalty Taking": 0.4,
        "Tackling":0.01
    }
    st_actual_bonus=sum(player_attributes[attr]*weight for attr,weight in st_bonus_weights.items())       
    st_bonus_weights_sum=sum(st_bonus_weights.values())
    st_normalized_bonus=sum(player_attributes[attr]*weight for attr, weight in st_bonus_weights.items())/st_bonus_weights_sum

    st_bonus_max=20*st_bonus_weights_sum
    technical_max=260
    mental_max=240
    physical_max=140

    st_sum_limit=technical_max+mental_max+physical_max+st_bonus_max
    st_sum=st_technical_weight+st_mental_weight+st_physical_weight+st_normalized_bonus

    player_rating=st_sum/st_sum_limit*1000        
    return player_rating



def numeric_to_letter(rating):
    if rating >= 90:
        return "A+"
    elif rating >= 85:
        return "A"
    elif rating >= 80:
        return "A-"
    elif rating >= 75:
        return "B+"
    elif rating >= 70:
        return "B"
    elif rating >= 65:
        return "B-"
    elif rating >= 60:
        return "C+"
    elif rating >= 55:
        return "C"
    elif rating >= 50:
        return "C-"
    elif rating >= 45:
        return "D"
    else:
        return "F"

def grading(player_attributes):
    ratings={
    "Fullback": fb(player_attributes),
    "Center Back": cb(player_attributes),
    "Center Mid": cm(player_attributes),
    #"Defensive Mid": 
    "Attacking Midfielder": cam(player_attributes),
    "Winger": winger(player_attributes),
    "Striker": st(player_attributes)
    }

    letter_grades={pos: numeric_to_letter(score)for pos,score in ratings.items()}

    best_position=max(ratings,key=ratings.get)
    top_3_positions=sorted(ratings,key=ratings.get,reverse=True)[:3]
    worst_position=min(ratings,key=ratings.get)
    
    return {
        "numeric_ratings": ratings,
        "letter_grades": letter_grades,
        "best_position": best_position,
        "top_3_positions": top_3_positions,
        "worst_position": worst_position
    }
    
def report(grading):
    ratings=grading["numeric_ratings"]
    grades=grading["letter_grades"]

    player_data_text="\n".join(
        f"{pos}:{ratings[pos]} ({grades[pos]})"
        for pos in ratings
    )

    prompt=f"""
You are a professional football scout. Here is the player's evaluation:
{player_data_text}
Best Position: {grading['best_position']}
Top 3 Positions: {', '.join(grading['top_3_positions'])}
Worst Position: {grading['worst_position']}

Write a detailed scouting report:
- Be very honest, if the player is bad, say in no uncertain terms that he is.
- Highlight technical, mental, and physical qualities
- Be realistic, avoid exaggeration.
- Suggest ideal roles and tactical fits.
- Write it in 3-4 paragraphs.
"""

    try:
        response=client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user","content":prompt}],
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error generating report: {e}"
    

def main():
    position=input("Which position is the player? (FB, CB, DM, CM, CAM, W, ST): ").strip().lower()
    clear_screen()
    position_map={
        "fb":("Fullback", fb),
        "cb":("Center Back", cb),
        "dm":("Defensive Mid",cm), #currently using cm, change into dm later
        "cm":("Center Mid", cm),
        "cam":("Attacking Midfielder", cam),
        "w":("Winger",winger),
        "st":("Striker",st)
    }

    if position in position_map:
        player_attributes=attributes()
        clear_screen()

        grading_result=grading(player_attributes)

        print("\n"+"="*50)
        print("PLAYER EVALUATION RESULTS")
        print("="*50)
        print(f"Scouted For Position: {position_map[position][0]}")
        print("="*50)

        for pos,rating in grading_result["numeric_ratings"].items():
            grade=grading_result["letter_grades"][pos]
            marker=" <- Primary" if pos==position_map[position][0] else ""
            print(f"{pos:<20}:{rating:5.1f} ({grade}) {marker}")

        scouting_report=report(grading_result)
        print(scouting_report)


if __name__=="__main__":
    main()