from pyscript import document, display

def general_weighted_average(e):
    first_name = document.getElementById('first_name').value
    last_name = document.getElementById('last_name').value

    science = float(document.getElementById('science').value)
    english = float(document.getElementById('english').value)
    math = float(document.getElementById('math').value)
    filipino = float(document.getElementById('filipino').value)
    ict = float(document.getElementById('ict').value)
    pe = float(document.getElementById('pe').value)

    subjects = ['Science', 'English', 'Math', 'Filipino', 'ICT', 'PE']

    units_subject = (5, 3, 2, 1) #weights per subject

    weighted_sum = (science * 5 + math * 5 + english * 5 + filipino * 3 + ict * 2 + pe * 1) #multiplies each grade by their weight
    total_units = (5 * 3) + 3 + 2 + 1 #total weights or units
    gwa = weighted_sum / total_units #calculates the general weighted average by dividing the sum and total units

    summary = f"""{subjects[0]}: {science:.0f}
        {subjects[1]}: {english:.0f}
        {subjects[2]}: {math:.0f}
        {subjects[3]}: {filipino:.0f}
        {subjects[4]}: {ict:.0f}
        {subjects[5]}: {pe:.0f}
            """
    display(f'Name: {first_name} {last_name}', target="student_info")
    document.getElementById("summary").innerHTML = f"<pre>{summary}</pre>"
    document.getElementById("output").innerHTML = f"Your General Weighted Average is <pre>{gwa}</pre>" 
