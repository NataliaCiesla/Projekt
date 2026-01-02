import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Czyszczenie danych
df = pd.read_csv('Superstore.csv', encoding='latin1')

mask = df['Sales'] == " 16GB"
df.loc[mask, 'Sales'] = df.loc[mask, 'Quantity']
df.loc[mask, 'Quantity'] = df.loc[mask, 'Discount']
df.loc[mask, 'Profit'] = df.loc[mask, 'Unnamed: 21']

# Funkcja konwertująca tekst na liczby 
def clean_numeric(val):
    if pd.isna(val): return 0.0
    val = str(val).replace('\xa0', '').replace(',', '.')
    try: return float(val)
    except: return 0.0

df['Sales'] = df['Sales'].apply(clean_numeric)
df['Profit'] = df['Profit'].apply(clean_numeric)
df['Order_Date'] = pd.to_datetime(df['Order_Date'])
df['Year'] = df['Order_Date'].dt.year

# Tworzenie histogramu 
plt.figure(figsize=(10, 6))
sns.histplot(df['Sales'], bins=50, kde=True, color='teal')
plt.title('Histogram: rozkład wartości sprzedaży')
plt.xlabel('Wartość sprzedaży')
plt.ylabel('Częstotliwość')
plt.xlim(0, 1500) 
plt.tight_layout()
plt.savefig('histogram_sales.png')

# Wykres słupkowy 
yearly_stats = df.groupby('Year')['Sales'].sum().reset_index()
plt.figure(figsize=(10, 6))
sns.barplot(data=yearly_stats, x='Year', y='Sales', hue='Year', palette='viridis', legend=False)
plt.title('Suma sprzedaży w podziale na lata (analiza trendu)')
plt.xlabel('Rok')
plt.ylabel('Suma sprzedaży')
plt.tight_layout()
plt.savefig('yearly_trend_bar.png')

# Wykres pudełkowy 
plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x='Category', y='Profit', showfliers=False, hue='Category', palette='Set2', legend=False)
plt.title('Wykres pudełkowy: zysk według kategorii')
plt.xlabel('Kategoria')
plt.ylabel('Zysk')
plt.tight_layout()
plt.savefig('boxplot_profit.png')

# Wykres rozrzutu
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='Sales', y='Profit', alpha=0.5, hue='Category')
plt.title('Wykres rozrzutu: sprzedaż vs zysk')
plt.xlabel('Sprzedaż')
plt.ylabel('Zysk')
plt.savefig('scatter_sales_profit.png')

# Wykres liniowy
df['Month_Num'] = df['Order_Date'].dt.month
monthly_avg = df.groupby('Month_Num')[['Sales', 'Profit']].mean().reset_index()
plt.figure(figsize=(12, 6))
plt.plot(monthly_avg['Month_Num'], monthly_avg['Sales'], marker='o', label='Średnia sprzedaży')
plt.plot(monthly_avg['Month_Num'], monthly_avg['Profit'], marker='s', label='Średnia zysku')
plt.xticks(range(1, 13), ['Sty', 'Lut', 'Mar', 'Kwi', 'Maj', 'Cze', 'Lip', 'Sie', 'Wrz', 'Paź', 'Lis', 'Gru'])
plt.title('Wykres liniowy: sezonowość miesięczna')
plt.legend()
plt.savefig('line_monthly_seasonality.png')

# Zapisywanie wykresu do pliku
plt.savefig('anomalie_wykres.png')

print("Wszystkie wykresy zostały zapisane pomyślnie.")