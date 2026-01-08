export interface Student {
    id: number;
    name: string;
    age: number;
    email: string;
}

export class StudentModel {
    constructor(public id: number, public name: string, public age: number, public email: string) {}

    // Additional methods for data manipulation can be added here
}