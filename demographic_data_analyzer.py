import pandas as pd

def calculate_demographic_data(print_data=True):
    # Read data from file
    df = pd.read_csv('adult.data.csv')
    print(df.head())


    # 1 - How many of each race are represented in this dataset? This should be a Pandas series with race names as the index labels.

    #Conta cada valor único na coluna
    race_count = df['race'].value_counts()


    # 2 - What is the average age of men?

    #Filtra para incluir apenas homens e calcula a média da coluna age
    average_age_men = df[df['sex']=='Male']['age'].mean().round(2)


    # 3 - What is the percentage of people who have a Bachelor's degree?

    #Calcula a porcentagem de pessoas com bacharelado na coluna education
    percentage_bachelors = df['education'].value_counts(normalize=True)['Bachelors']*100
    percentage_bachelors = round(percentage_bachelors, 2)


    # 4 & 5 - What percentage of people with advanced education (`Bachelors`, `Masters`, or `Doctorate`) make more than 50K? What percentage of people without advanced education make more than 50K? with and without `Bachelors`, `Masters`, or `Doctorate`

    # Define as colunas de educação avançada e não avançada usando um filtro de valores em uma lista
    higher_education = df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])
    lower_education = df['education'].isin(['HS-grad', 'Some-college', '10th', '11th', '12th', '1st-4th', '5th-6th', '7th-8th', '9th', 'Preschool'])

    #faz o calculo de pessoa aplicando os filtros de educação e salario
    higher_education_rich =  df[higher_education & (df['salary'] == '>50K')].shape[0] / df[higher_education].shape[0] * 100
    higher_education_rich = round(higher_education_rich, 2)

    lower_education_rich = df[lower_education & (df['salary'] == '>50K')].shape[0] / df[lower_education].shape[0] * 100
    lower_education_rich = round(lower_education_rich, 2)

    # 6 - What is the minimum number of hours a person works per week (hours-per-week feature)?

    #Calcula o valor mínimo da coluna hours-per-week
    min_work_hours = df['hours-per-week'].min()

    # 7 - What percentage of the people who work the minimum number of hours per week have a salary of >50K?

    #identifica quantas vezes o valor mínimo aparece na coluna hours-per-week
    num_min_workers = df[ df['hours-per-week'] == min_work_hours].shape[0]

    #filtra quantas pessoas trabalham o mínimo de horas e ganham mais de 50K
    rich_percentage = df[(df['hours-per-week'] == min_work_hours) & (df['salary'] == '>50K')].shape[0] / num_min_workers * 100
    rich_percentage = round(rich_percentage, 2)

    # 8 & 9 - What country has the highest percentage of people that earn >50K?

    #Identifica o país com mais pessoas que ganham mais de 50K aplicando filtro na coluna native-country e salary
    highest_earning_country = df['native-country'].value_counts().idxmax()
    highest_earning_country_percentage = df[df['salary'] == '>50K']['native-country'].value_counts(normalize=True).max() * 100
    highest_earning_country_percentage = round(highest_earning_country_percentage, 2)
    

    # 10 - Identify the most popular occupation for those who earn >50K in India.

    #Filtra a coluna occupation para pessoas que ganham mais de 50K e são da Índia
    top_IN_occupation = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]['occupation'].value_counts().idxmax()


    if print_data:
        print("Number of each race:\n", race_count) 
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage':
        highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }

