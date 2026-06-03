import tkinter as tk
import requests

def FindDostop():
    city = entry.get()
    landmarks_list.delete(0, tk.END)  # Очищаем список

    try:
        url = f"https://nominatim.openstreetmap.org/search?q={city}&format=json&limit=1"
        headers = {"User-Agent": "MyApp/1.0"}
        resp = requests.get(url, headers=headers)
        data = resp.json()

        if not data:
            landmarks_list.insert(tk.END, "Город не найден")
            return

        lat = data[0]['lat']
        lon = data[0]['lon']

        query = f"""[out:json];(node["tourism"="attraction"](around:5000,{lat},{lon});node["historic"="monument"](around:5000,{lat},{lon}););out body 5;"""

        resp2 = requests.post("https://overpass-api.de/api/interpreter",data=query, headers=headers)
        data2 = resp2.json()
        count = 0
        for item in data2.get('elements', []):
            name = item.get('tags', {}).get('name')
            if name:
                landmarks_list.insert(tk.END, name)
                count += 1
                if count >= 2:
                    break

        if count == 0:
            landmarks_list.insert(tk.END, "Ничего не найдено")

    except:
        landmarks_list.insert(tk.END, "Ошибка интернета")

root = tk.Tk()
root.title("Достопримечательности")
root.geometry("550x950")

tk.Label(root, text="Введите город: (например: London)",font=('Arial', 15)).pack(pady=10)
entry = tk.Entry(root, width=35,font=('Arial', 15))
entry.pack()

tk.Button(root, text="Найти достопремечательности", command=FindDostop,font=('Arial', 12),bg='green').pack(pady=15)
tk.Label(root, text="Достопримечательности:",font=('Arial', 12)).pack()
landmarks_list = tk.Listbox(root, height=30, width=45,font=('Arial', 15))
landmarks_list.pack(pady=10)

root.mainloop()