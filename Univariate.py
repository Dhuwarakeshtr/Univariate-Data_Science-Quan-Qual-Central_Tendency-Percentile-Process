class Univariate():

    def quanQual(dataset):
        Quan=[]
        Qual=[]
        for columnNames in dataset.columns:
            if(dataset[columnNames].dtypes=='O'):
                Qual.append(columnNames)
            else:
                Quan.append(columnNames)
        return Quan,Qual