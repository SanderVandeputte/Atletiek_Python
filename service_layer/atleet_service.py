from data_layer.atleet_repository import get_atleet

def get_atleet_display_name(atleet_id):
    atleet = get_atleet(atleet_id)
    if atleet: 
        return f"{atleet.voornaam} {atleet.achternaam} ({atleet.club})"
    return "atleet niet gevonden"