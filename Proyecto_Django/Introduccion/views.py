#EJERCICIOS DE LA LECCION 1 
    # from django.shortcuts import render
    # from django.http import HttpResponse 

    # def Introduccion(request):
        # Primer ejercicio  ->  return HttpResponse("Hola") 
        # Segundo ejercicio  ->  mensaje = 1 + 1 return HttpResponse(str(mensaje))
        # Tercer ejercicio  ->  html = "<h1>Hola</h1>" return HttpResponse(html)

#EJERCICIOS DE LA LECCION 2
    # from django.shortcuts import render 
    # from django.http import HttpResponse

    # def Introduccion(request): 
        # Primer ejercicio  ->  return render(request, 'index.html')
        # Segundo ejercicio  ->  myContext = { "variable1" : "Proceso modificado"} return render(request, 'index.html', myContext)
        # Tercer ejercicio  ->  mensaje = 1 + 1 myContext = {"variable1" : "Proceso modificado", "variable2" : str(mensaje)} return render(request, 'index.html', myContext)

#EJERCICIOS DE LA LECCION 3
    # from django.shortcuts import render

    # def Introduccion(request):
        # Primer ejercicio  ->  data = request.POST.get('name') print(data) return render(request, 'formulario.html', {'data':data})
        # Segundo ejercicio  ->  data = request.POST.get('name') try: datos = data datos = datos.replace("https://", " ") data = datos except: data = data print(data) return render(request, 'formulario.html', {'data':data})
        # Tercer ejercicio  ->  data = request.POST.get('name') try: datos = data if datos == "Hola": data = "Hola, ¿Como estás?" except: data = data print(data) return render(request, 'formulario.html', {'data':data})

#EJERCICIOS DE LA LECCION 4
    # from django.shortcuts import render, HttpResponse
    # from .models import Details

    # def Introduccion(request):
    	# Primer ejercicio  ->  if request.method == 'POST': type = request.POST['type'] name = request.POST['name'] print (type,name) obj = Details() obj.type = type obj.name = name obj.save() return render(request,'tabla.html')
	
#EJERCICIOS DE LA LECCION 5


from django.shortcuts import render, HttpResponse
from .models import Details

def Introduccion(request):
	# Primer ejercicio  ->  data = request.POST.get("name") try: datos = data extraccion_SQL = Details.objects.get(id=datos) data = (extraccion_SQL.name, extraccion_SQL.type) except: data = data print(data) return render(request, 'consulta.html', {'data':data})
    data = request.POST.get("name") 
    try:
        datos = data
        extraccion_SQL = Details.objects.get(id=datos)
        data = (extraccion_SQL.name)
    except:
        data = data
    print(data)
    return render(request, 'consulta.html', {'data':data})